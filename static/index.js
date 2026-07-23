// State management
let currentPanel = "dashboard";
let documentList = [];
let chatHistory = [];
let activeAnalysisController = null;
let analysisTimerInterval = null;
let attachedReportName = null;
let attachedReportContent = null;
let currentReportMarkdown = "";

// Default suggestions
const DEFAULT_SUGGESTIONS = [
    "Show me all manual approval steps across the procedures.",
    "What are the operational resilience requirements under DORA?",
    "Review the AI Governance rules and list the constraints.",
    "Summarize the KYC onboarding procedure and citation references."
];

// Document content cache
const DOC_CONTENT_CACHE = {};

// Initialize application
document.addEventListener("DOMContentLoaded", () => {
    initNav();
    initTheme();
    initFontSize();
    initMobileNav();
    initDocumentUpload();
    initChatReportAttachment();
    loadDocuments();
    initChat();
    initAnalysis();
    populateSuggestions(DEFAULT_SUGGESTIONS);
});

// Theme Management
function initTheme() {
    const toggleBtnSidebar = document.getElementById("theme-toggle");
    const toggleBtnHeader = document.getElementById("theme-toggle-header");
    const currentTheme = localStorage.getItem("theme") || "dark";
    
    document.documentElement.setAttribute("data-theme", currentTheme);
    updateThemeButtons(currentTheme);
    
    const toggleTheme = () => {
        const current = document.documentElement.getAttribute("data-theme");
        const nextTheme = current === "dark" ? "light" : "dark";
        document.documentElement.setAttribute("data-theme", nextTheme);
        localStorage.setItem("theme", nextTheme);
        updateThemeButtons(nextTheme);
    };

    if (toggleBtnSidebar) toggleBtnSidebar.addEventListener("click", toggleTheme);
    if (toggleBtnHeader) toggleBtnHeader.addEventListener("click", toggleTheme);
}

function updateThemeButtons(theme) {
    const toggleBtnSidebar = document.getElementById("theme-toggle");
    const toggleBtnHeader = document.getElementById("theme-toggle-header");

    const contentDark = '<i class="fa-solid fa-sun"></i> <span>Light Mode</span>';
    const contentLight = '<i class="fa-solid fa-moon"></i> <span>Dark Mode</span>';

    if (toggleBtnSidebar) {
        toggleBtnSidebar.innerHTML = theme === "dark" ? contentDark : contentLight;
    }
    if (toggleBtnHeader) {
        toggleBtnHeader.innerHTML = theme === "dark" ? contentDark : contentLight;
    }
}

// Text Size Control
function initFontSize() {
    const currentSize = localStorage.getItem("fontSize") || "medium";
    setFontSize(currentSize);

    const sizeBtns = document.querySelectorAll(".size-btn");
    sizeBtns.forEach(btn => {
        btn.addEventListener("click", () => {
            const size = btn.getAttribute("data-size");
            setFontSize(size);
        });
    });
}

function setFontSize(size) {
    document.documentElement.setAttribute("data-font-size", size);
    localStorage.setItem("fontSize", size);

    const sizeBtns = document.querySelectorAll(".size-btn");
    sizeBtns.forEach(btn => {
        if (btn.getAttribute("data-size") === size) {
            btn.classList.add("active");
        } else {
            btn.classList.remove("active");
        }
    });
}

// Mobile Navigation & Drawer
function initMobileNav() {
    const mobileMenuToggle = document.getElementById("mobile-menu-toggle");
    const sidebarCloseBtn = document.getElementById("sidebar-close-btn");
    const sidebarBackdrop = document.getElementById("sidebar-backdrop");
    const sidebar = document.getElementById("app-sidebar");

    const openSidebar = () => {
        if (sidebar) sidebar.classList.add("active");
        if (sidebarBackdrop) sidebarBackdrop.classList.add("active");
    };

    const closeSidebar = () => {
        if (sidebar) sidebar.classList.remove("active");
        if (sidebarBackdrop) sidebarBackdrop.classList.remove("active");
    };

    if (mobileMenuToggle) mobileMenuToggle.addEventListener("click", openSidebar);
    if (sidebarCloseBtn) sidebarCloseBtn.addEventListener("click", closeSidebar);
    if (sidebarBackdrop) sidebarBackdrop.addEventListener("click", closeSidebar);
}

// Navigation Tab Management
function initNav() {
    const navItems = document.querySelectorAll(".nav-item");
    navItems.forEach(item => {
        item.addEventListener("click", (e) => {
            e.preventDefault();
            const target = item.getAttribute("data-target");
            switchPanel(target);
        });
    });
}

function switchPanel(panelId) {
    // Update active nav item
    document.querySelectorAll(".nav-item").forEach(item => {
        if (item.getAttribute("data-target") === panelId) {
            item.classList.add("active");
        } else {
            item.classList.remove("active");
        }
    });
    
    // Update active panel
    document.querySelectorAll(".content-panel").forEach(panel => {
        if (panel.id === `panel-${panelId}`) {
            panel.classList.add("active");
        } else {
            panel.classList.remove("active");
        }
    });

    // Close mobile drawer if open
    const sidebar = document.getElementById("app-sidebar");
    const sidebarBackdrop = document.getElementById("sidebar-backdrop");
    if (sidebar) sidebar.classList.remove("active");
    if (sidebarBackdrop) sidebarBackdrop.classList.remove("active");
    
    currentPanel = panelId;
}

// Document Upload Management
function initDocumentUpload() {
    const uploadBtn = document.getElementById("btn-upload-policy");
    const fileInput = document.getElementById("policy-file-input");

    if (uploadBtn && fileInput) {
        uploadBtn.addEventListener("click", () => fileInput.click());
        fileInput.addEventListener("change", async (e) => {
            const file = e.target.files[0];
            if (!file) return;

            uploadBtn.disabled = true;
            uploadBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Uploading...';

            const formData = new FormData();
            formData.append("file", file);

            try {
                const res = await fetch("/api/documents/upload", {
                    method: "POST",
                    body: formData
                });
                const data = await res.json();
                if (res.ok) {
                    await loadDocuments();
                    alert(data.message || "File uploaded successfully!");
                } else {
                    alert(`Upload failed: ${data.detail || "Error uploading file"}`);
                }
            } catch (err) {
                alert(`Upload error: ${err.message}`);
            } finally {
                uploadBtn.disabled = false;
                uploadBtn.innerHTML = '<i class="fa-solid fa-cloud-arrow-up"></i> Upload Policy File';
                fileInput.value = "";
            }
        });
    }
}

// Load documents metadata
async function loadDocuments() {
    try {
        const res = await fetch("/api/documents");
        const data = await res.json();
        
        documentList = data.documents;
        
        // Update stats
        document.getElementById("stat-files").innerText = documentList.length;
        document.getElementById("stat-chars").innerText = data.total_characters.toLocaleString();
        document.getElementById("stat-tokens").innerText = `~${data.total_tokens_est.toLocaleString()}`;
        
        // Populate documents table
        const tbody = document.getElementById("document-table-body");
        tbody.innerHTML = "";
        
        documentList.forEach(doc => {
            const tr = document.createElement("tr");
            tr.innerHTML = `
                <td><strong>${doc.name}</strong></td>
                <td>${doc.characters.toLocaleString()}</td>
                <td>~${doc.tokens.toLocaleString()}</td>
                <td><span class="status-tag">${doc.status}</span></td>
                <td>
                    <div style="display:flex;gap:0.4rem;">
                        <button class="btn btn-muted btn-view" data-file="${doc.name}"><i class="fa-solid fa-eye"></i> View</button>
                        <button class="btn btn-danger btn-delete" data-file="${doc.name}"><i class="fa-solid fa-trash"></i> Delete</button>
                    </div>
                </td>
            `;
            tbody.appendChild(tr);
        });
        
        // Add event listeners to View buttons
        tbody.querySelectorAll(".btn-view").forEach(btn => {
            btn.addEventListener("click", () => {
                const filename = btn.getAttribute("data-file");
                viewDocumentContent(filename);
            });
        });

        // Add event listeners to Delete buttons
        tbody.querySelectorAll(".btn-delete").forEach(btn => {
            btn.addEventListener("click", async () => {
                const filename = btn.getAttribute("data-file");
                if (!confirm(`Are you sure you want to remove ${filename} from the policies bucket folder?`)) return;

                btn.disabled = true;
                btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i>';

                try {
                    const resDel = await fetch(`/api/documents/${encodeURIComponent(filename)}`, {
                        method: "DELETE"
                    });
                    if (resDel.ok) {
                        await loadDocuments();
                    } else {
                        const errData = await resDel.json();
                        alert(`Delete failed: ${errData.detail || "Unknown error"}`);
                    }
                } catch (e) {
                    alert(`Delete error: ${e.message}`);
                }
            });
        });
        
    } catch (e) {
        console.error("Error loading documents:", e);
    }
}

// View document contents in the explorer pane
async function viewDocumentContent(filename) {
    const viewerTitle = document.getElementById("viewer-title");
    const viewerContent = document.getElementById("viewer-content");
    const closeBtn = document.getElementById("viewer-close");
    
    viewerTitle.innerText = filename;
    viewerContent.classList.remove("empty");
    closeBtn.classList.remove("hidden");
    viewerContent.innerHTML = '<div class="empty-state"><i class="fa-solid fa-spinner fa-spin"></i><p>Loading document content...</p></div>';
    
    // Check local cache first
    if (DOC_CONTENT_CACHE[filename]) {
        viewerContent.innerText = DOC_CONTENT_CACHE[filename];
        return;
    }
    
    try {
        // Fetch complete corpus, parse it out in JS for view
        const res = await fetch("/api/documents");
        const data = await res.json();
        
        // Since get_complete_corpus concatenates everything, we can grab document details
        // Or write a small backend call if needed, but since metadata has char size, we can fetch
        // and parse it out. Let's create an endpoint on backend if needed, or query it.
        // Wait, since we loaded metadata, let's extract document text from corpus text.
        const res2 = await fetch("/api/chat", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                message: `Excerpts and content retrieval: Read the cached document "${filename}" and print its full raw text content verbatim. Do not summarize or format. Just output the content.`,
                history: [],
                model_tier: "fast"
            })
        });
        
        // Read SSE stream
        const reader = res2.body.getReader();
        const decoder = new TextDecoder();
        let text = "";
        
        while (true) {
            const { value, done } = await reader.read();
            if (done) break;
            
            const chunk = decoder.decode(value);
            const lines = chunk.split("\n");
            for (const line of lines) {
                if (line.startsWith("data: ")) {
                    try {
                        const dataVal = JSON.parse(line.substring(6).trim());
                        if (dataVal.type === "FINAL_RESPONSE") {
                            text += dataVal.content;
                            viewerContent.innerText = text;
                        }
                    } catch (err) {}
                }
            }
        }
        
        DOC_CONTENT_CACHE[filename] = text;
        
    } catch (e) {
        viewerContent.innerText = `Error loading document content: ${e.message}`;
    }
    
    closeBtn.addEventListener("click", () => {
        viewerTitle.innerText = "Select a Document to View";
        viewerContent.classList.add("empty");
        closeBtn.classList.add("hidden");
        viewerContent.innerHTML = `
            <div class="empty-state">
                <i class="fa-solid fa-file-import"></i>
                <p>Click the "View" button next to any document to inspect its text content and section layout.</p>
            </div>
        `;
    });
}

// Chat UI logic
function initChat() {
    const chatInput = document.getElementById("chat-input");
    const sendBtn = document.getElementById("btn-send-chat");
    const clearBtn = document.getElementById("btn-clear-chat");
    
    // Auto-resize textarea
    chatInput.addEventListener("input", () => {
        chatInput.style.height = "auto";
        chatInput.style.height = `${chatInput.scrollHeight}px`;
        sendBtn.disabled = !chatInput.value.trim();
    });
    
    // Handle Enter send / Shift+Enter newline
    chatInput.addEventListener("keydown", (e) => {
        if (e.key === "Enter" && !e.shiftKey) {
            e.preventDefault();
            sendMessage();
        }
    });
    
    sendBtn.addEventListener("click", sendMessage);
    clearBtn.addEventListener("click", clearChat);
}

function clearChat() {
    chatHistory = [];
    const chatMessages = document.getElementById("chat-messages");
    chatMessages.innerHTML = `
        <div class="msg system">
            <div class="msg-bubble">
                <p>Welcome! I am your Senior Enterprise Transformation Analyst. I have indexed the entire policy framework of the organization, complete with standard regulatory reference systems (DORA, EU AI Act, GDPR Article 22, BCBS 239). Ask me any question, and I will cite specific document sections in my answers.</p>
            </div>
        </div>
    `;
    populateSuggestions(DEFAULT_SUGGESTIONS);
}

function populateSuggestions(suggestions) {
    const container = document.getElementById("chat-suggestions");
    container.innerHTML = "";
    suggestions.forEach(s => {
        const btn = document.createElement("button");
        btn.className = "suggestion-btn";
        btn.innerText = s;
        btn.addEventListener("click", () => {
            document.getElementById("chat-input").value = s;
            document.getElementById("btn-send-chat").disabled = false;
            sendMessage();
        });
        container.appendChild(btn);
    });
}

// Attach Report to Chat Modal & State
function initChatReportAttachment() {
    const attachBtn = document.getElementById("btn-attach-report");
    const modal = document.getElementById("attach-report-modal");
    const closeModalBtn = document.getElementById("btn-close-report-modal");
    const reportListContainer = document.getElementById("report-list-container");
    const removeAttachmentBtn = document.getElementById("btn-remove-attachment");
    const banner = document.getElementById("attached-report-banner");
    const bannerName = document.getElementById("attached-report-name");

    if (attachBtn) {
        attachBtn.addEventListener("click", async () => {
            modal.classList.remove("hidden");
            reportListContainer.innerHTML = '<div class="empty-state"><i class="fa-solid fa-spinner fa-spin"></i> Loading reports...</div>';

            try {
                const res = await fetch("/api/reports");
                const data = await res.json();
                const reports = data.reports || [];

                if (reports.length === 0) {
                    reportListContainer.innerHTML = '<div class="empty-state"><p>No exported reports found in bucket yet. Generate a report in the Analysis tab first!</p></div>';
                    return;
                }

                reportListContainer.innerHTML = "";
                reports.forEach(r => {
                    const item = document.createElement("div");
                    item.className = "report-item";
                    item.innerHTML = `
                        <div class="report-item-info">
                            <strong><i class="fa-solid fa-file-lines"></i> ${r.name}</strong>
                            <span>Source: ${r.source} • Modified: ${r.modified}</span>
                        </div>
                        <button class="btn btn-primary btn-select-report" data-name="${r.name}"><i class="fa-solid fa-paperclip"></i> Attach</button>
                    `;
                    reportListContainer.appendChild(item);
                });

                reportListContainer.querySelectorAll(".btn-select-report").forEach(btn => {
                    btn.addEventListener("click", async () => {
                        const filename = btn.getAttribute("data-name");
                        btn.disabled = true;
                        btn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i>';

                        try {
                            const resContent = await fetch(`/api/reports/${encodeURIComponent(filename)}`);
                            const dataContent = await resContent.json();

                            if (resContent.ok) {
                                attachedReportName = filename;
                                attachedReportContent = dataContent.content;

                                bannerName.innerText = filename;
                                banner.classList.remove("hidden");
                                modal.classList.add("hidden");
                            } else {
                                alert(`Failed to load report: ${dataContent.detail || "Error"}`);
                            }
                        } catch (err) {
                            alert(`Error loading report: ${err.message}`);
                        }
                    });
                });
            } catch (e) {
                reportListContainer.innerHTML = `<div class="empty-state" style="color:var(--error-color)">Error loading reports: ${e.message}</div>`;
            }
        });
    }

    if (closeModalBtn) {
        closeModalBtn.addEventListener("click", () => modal.classList.add("hidden"));
    }

    if (removeAttachmentBtn) {
        removeAttachmentBtn.addEventListener("click", () => {
            attachedReportName = null;
            attachedReportContent = null;
            banner.classList.add("hidden");
            bannerName.innerText = "None";
        });
    }
}

async function sendMessage() {
    const inputEl = document.getElementById("chat-input");
    const message = inputEl.value.trim();
    if (!message) return;
    
    // Reset input size
    inputEl.value = "";
    inputEl.style.height = "auto";
    document.getElementById("btn-send-chat").disabled = true;
    
    // Add user message to UI
    appendMessage("user", message);
    
    // Add loading placeholder for assistant
    const assistantMsgEl = appendMessage("system", '<i class="fa-solid fa-spinner fa-spin"></i> Analyst is reviewing corpus...');
    
    // Show thought panel if model is reasoning
    const modelTier = document.getElementById("chat-model-select").value;
    const thoughtContainer = document.getElementById("streaming-thought-container");
    const thoughtText = document.getElementById("streaming-thought-text");
    
    if (modelTier === "reasoning") {
        thoughtContainer.classList.remove("hidden");
        thoughtText.innerText = "Analyzing query vectors and initializing cached context...";
    } else {
        thoughtContainer.classList.add("hidden");
    }
    
    try {
        const response = await fetch("/api/chat", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                message: message,
                history: chatHistory,
                model_tier: modelTier,
                attached_report: attachedReportContent
            })
        });
        
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        
        let assistantContent = "";
        let thoughtsContent = "";
        let bubbleBody = assistantMsgEl.querySelector(".msg-bubble");
        bubbleBody.innerHTML = ""; // Clear loading state
        
        while (true) {
            const { value, done } = await reader.read();
            if (done) break;
            
            const chunk = decoder.decode(value);
            const lines = chunk.split("\n");
            
            for (const line of lines) {
                if (line.trim().startsWith("data: ")) {
                    const dataStr = line.substring(6).trim();
                    if (dataStr === "[DONE]") continue;
                    
                    try {
                        const payload = JSON.parse(dataStr);
                        if (payload.type === "THOUGHT") {
                            thoughtsContent += payload.content;
                            thoughtText.innerText = thoughtsContent;
                            // Scroll thoughts
                            thoughtContainer.scrollTop = thoughtContainer.scrollHeight;
                        } else if (payload.type === "FINAL_RESPONSE") {
                            assistantContent += payload.content;
                            bubbleBody.innerHTML = renderMarkdown(assistantContent);
                            // Scroll chat window
                            const chatMessages = document.getElementById("chat-messages");
                            chatMessages.scrollTop = chatMessages.scrollHeight;
                        }
                    } catch (err) {
                        console.error("JSON parse error on stream chunk:", err, dataStr);
                    }
                }
            }
        }
        
        // Hide thoughts container empty block if thoughts were generated
        if (!thoughtsContent && modelTier === "reasoning") {
            thoughtContainer.classList.add("hidden");
        }
        
        // Save to conversational history
        chatHistory.push({ role: "user", content: message });
        chatHistory.push({ role: "model", content: assistantContent });
        
        // Request dynamic follow-up suggestions from model based on recent history
        updateSuggestions(message, assistantContent);
        
    } catch (e) {
        bubbleBody.innerHTML = `<span style="color:var(--error-color)"><i class="fa-solid fa-triangle-exclamation"></i> Error generating response: ${e.message}</span>`;
    }
}

async function updateSuggestions(userMsg, assistantMsg) {
    // Generate follow-up suggestions dynamically
    try {
        const res = await fetch("/api/chat", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
                message: `Based on the user's query: "${userMsg}" and your answer: "${assistantMsg}", suggest exactly 3 short follow-up prompts the user could ask next. Return them as a JSON list, e.g. ["prompt 1", "prompt 2", "prompt 3"]. Do not output anything else.`,
                history: [],
                model_tier: "fast"
            })
        });
        
        // Read SSE stream
        const reader = res.body.getReader();
        const decoder = new TextDecoder();
        let text = "";
        
        while (true) {
            const { value, done } = await reader.read();
            if (done) break;
            const chunk = decoder.decode(value);
            const lines = chunk.split("\n");
            for (const line of lines) {
                if (line.startsWith("data: ")) {
                    try {
                        const dataVal = JSON.parse(line.substring(6).trim());
                        if (dataVal.type === "FINAL_RESPONSE") {
                            text += dataVal.content;
                        }
                    } catch (err) {}
                }
            }
        }
        
        // Clean and parse text
        const jsonMatch = text.match(/\[[\s\S]*?\]/);
        if (jsonMatch) {
            const list = JSON.parse(jsonMatch[0]);
            populateSuggestions(list);
        } else {
            populateSuggestions(DEFAULT_SUGGESTIONS);
        }
    } catch (e) {
        // Fallback to default on error
        populateSuggestions(DEFAULT_SUGGESTIONS);
    }
}

function appendMessage(role, content) {
    const chatMessages = document.getElementById("chat-messages");
    const msgEl = document.createElement("div");
    msgEl.className = `msg ${role}`;
    msgEl.innerHTML = `
        <div class="msg-bubble">
            ${role === "user" ? escapeHtml(content) : content}
        </div>
    `;
    chatMessages.appendChild(msgEl);
    chatMessages.scrollTop = chatMessages.scrollHeight;
    return msgEl;
}

// Operating Model Assessment Analysis logic
function initAnalysis() {
    const startBtn = document.getElementById("btn-start-analysis");
    startBtn.addEventListener("click", runTransformationAssessment);
}

async function runTransformationAssessment() {
    const startBtn = document.getElementById("btn-start-analysis");
    const timerDiv = document.getElementById("analysis-timer");
    const timerVal = document.getElementById("timer-val");
    const reportOutput = document.getElementById("report-output");
    const copyBtn = document.getElementById("btn-copy-report");
    const exportBtn = document.getElementById("btn-export-report");
    
    // Clear and prepare UI
    reportOutput.innerHTML = "";
    reportOutput.classList.remove("empty");
    timerDiv.classList.remove("hidden");
    startBtn.disabled = true;
    startBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Running Analysis...';
    
    // Reset stepper
    document.querySelectorAll(".step").forEach((el, idx) => {
        el.className = "step";
    });
    document.getElementById("step-0").className = "step active";
    
    // Start Timer
    let seconds = 0;
    timerVal.innerText = "00:00";
    analysisTimerInterval = setInterval(() => {
        seconds++;
        const mins = String(Math.floor(seconds / 60)).padStart(2, '0');
        const secs = String(seconds % 60).padStart(2, '0');
        timerVal.innerText = `${mins}:${secs}`;
    }, 1000);
    
    let reportText = "";
    
    try {
        const response = await fetch("/api/analysis", {
            method: "POST"
        });
        
        const reader = response.body.getReader();
        const decoder = new TextDecoder();
        
        while (true) {
            const { value, done } = await reader.read();
            if (done) break;
            
            const chunk = decoder.decode(value);
            const lines = chunk.split("\n");
            
            for (const line of lines) {
                if (line.trim().startsWith("data: ")) {
                    const dataStr = line.substring(6).trim();
                    if (dataStr === "[DONE]") continue;
                    
                    try {
                        const payload = JSON.parse(dataStr);
                        if (payload.type === "STATUS") {
                            // Update timeline state based on status text
                            const statusText = payload.content;
                            updateTimelineStatus(statusText);
                            reportOutput.innerHTML += `<div class="thinking-in-line"><i class="fa-solid fa-circle-notch fa-spin"></i> ${statusText}</div>`;
                            reportOutput.scrollTop = reportOutput.scrollHeight;
                        } else if (payload.type === "CONTENT") {
                            // Clear status loader lines
                            const loaders = reportOutput.querySelectorAll(".thinking-in-line");
                            loaders.forEach(l => l.remove());
                            
                            reportText += payload.content;
                            currentReportMarkdown = reportText;
                            reportOutput.innerHTML = renderMarkdown(reportText);
                            reportOutput.scrollTop = reportOutput.scrollHeight;
                        } else if (payload.type === "ERROR") {
                            reportOutput.innerHTML += `<div style="color:var(--error-color);margin: 1rem 0;"><i class="fa-solid fa-circle-exclamation"></i> ${payload.content}</div>`;
                        }
                    } catch (err) {
                        console.error("Error parsing analysis stream:", err, dataStr);
                    }
                }
            }
        }
        
        // Remove remaining loaders
        const loaders = reportOutput.querySelectorAll(".thinking-in-line");
        loaders.forEach(l => l.remove());
        
        // Finalize stepper done state
        document.querySelectorAll(".step").forEach(el => {
            el.className = "step done";
        });
        
        // Show action buttons
        copyBtn.classList.remove("hidden");
        exportBtn.classList.remove("hidden");

        copyBtn.onclick = () => {
            navigator.clipboard.writeText(reportText);
            copyBtn.innerHTML = '<i class="fa-solid fa-check"></i> Copied!';
            setTimeout(() => {
                copyBtn.innerHTML = '<i class="fa-solid fa-copy"></i> Copy Markdown';
            }, 2000);
        };

        exportBtn.onclick = async () => {
            if (!reportText) return;
            exportBtn.disabled = true;
            exportBtn.innerHTML = '<i class="fa-solid fa-spinner fa-spin"></i> Exporting...';
            try {
                const resExp = await fetch("/api/reports/export", {
                    method: "POST",
                    headers: { "Content-Type": "application/json" },
                    body: JSON.stringify({
                        report_markdown: reportText,
                        filename: "transformation_report.md"
                    })
                });
                const dataExp = await resExp.json();
                if (resExp.ok) {
                    exportBtn.innerHTML = '<i class="fa-solid fa-check"></i> Exported to Bucket!';
                    setTimeout(() => {
                        exportBtn.innerHTML = '<i class="fa-solid fa-cloud-arrow-up"></i> Export to Bucket';
                        exportBtn.disabled = false;
                    }, 3000);
                } else {
                    alert(`Export failed: ${dataExp.detail || "Error"}`);
                    exportBtn.disabled = false;
                    exportBtn.innerHTML = '<i class="fa-solid fa-cloud-arrow-up"></i> Export to Bucket';
                }
            } catch (err) {
                alert(`Export error: ${err.message}`);
                exportBtn.disabled = false;
                exportBtn.innerHTML = '<i class="fa-solid fa-cloud-arrow-up"></i> Export to Bucket';
            }
        };
        
    } catch (e) {
        reportOutput.innerHTML += `<div style="color:var(--error-color)"><i class="fa-solid fa-triangle-exclamation"></i> Analysis crashed: ${e.message}</div>`;
    } finally {
        clearInterval(analysisTimerInterval);
        startBtn.disabled = false;
        startBtn.innerHTML = '<i class="fa-solid fa-play"></i> Run Assessment';
    }
}

function updateTimelineStatus(statusText) {
    // Map phase text to step index
    let activeIndex = -1;
    if (statusText.includes("Executive Summary")) activeIndex = 0;
    else if (statusText.includes("Phase 1")) activeIndex = 1;
    else if (statusText.includes("Phase 2")) activeIndex = 2;
    else if (statusText.includes("Phase 3")) activeIndex = 3;
    else if (statusText.includes("Phase 4")) activeIndex = 4;
    else if (statusText.includes("Phase 5")) activeIndex = 5;
    else if (statusText.includes("Phase 6")) activeIndex = 6;
    
    if (activeIndex !== -1) {
        document.querySelectorAll(".step").forEach((el, idx) => {
            if (idx < activeIndex) {
                el.className = "step done";
            } else if (idx === activeIndex) {
                el.className = "step active";
            } else {
                el.className = "step";
            }
        });
    }
}

// Markdown Compiler
function renderMarkdown(md) {
    if (!md) return "";
    
    let html = md
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
        
    // Replace citations like [document name § section / page] with a styled span
    html = html.replace(/\[(.*?§.*?)\]/g, '<span class="citation">$1</span>');
    html = html.replace(/\[ANALYST INFERENCE\]/g, '<span class="citation" style="background-color:rgba(245,158,11,0.08);color:var(--warning-color)">ANALYST INFERENCE</span>');

    // Headers
    html = html.replace(/^### (.*?)$/gm, '<h3>$1</h3>');
    html = html.replace(/^## (.*?)$/gm, '<h2>$1</h2>');
    html = html.replace(/^# (.*?)$/gm, '<h1>$1</h1>');
    
    // Bold
    html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // Code block
    html = html.replace(/```(.*?)```/gs, '<pre><code>$1</code></pre>');
    html = html.replace(/`(.*?)`/g, '<code>$1</code>');
    
    // Lists
    html = html.replace(/^\- (.*?)$/gm, '<li>$1</li>');
    
    // Table parser (markdown tables)
    let lines = html.split('\n');
    let inTable = false;
    let tableRows = [];
    for (let i = 0; i < lines.length; i++) {
        let line = lines[i].trim();
        if (line.startsWith('|') && line.endsWith('|')) {
            if (!inTable) {
                inTable = true;
                tableRows = [];
            }
            let cells = line.split('|').slice(1, -1).map(c => c.trim());
            if (cells.every(c => c.match(/^:?-+:?$/))) {
                lines[i] = "";
                continue;
            }
            tableRows.push(cells);
            lines[i] = ""; 
        } else {
            if (inTable && tableRows.length > 0) {
                inTable = false;
                let tableHtml = "<table><thead><tr>";
                tableHtml += tableRows[0].map(c => `<th>${c}</th>`).join("");
                tableHtml += "</tr></thead><tbody>";
                for (let r = 1; r < tableRows.length; r++) {
                    tableHtml += "<tr>";
                    tableHtml += tableRows[r].map(c => `<td>${c}</td>`).join("");
                    tableHtml += "</tr>";
                }
                tableHtml += "</tbody></table>";
                lines[i - tableRows.length - 1] = tableHtml;
                tableRows = [];
            }
        }
    }
    html = lines.join('\n');
    
    html = html.replace(/\n/g, '<br>');
    html = html.replace(/<(h1|h2|h3|h4|table|thead|tbody|tr|th|td|pre|code)><br>/g, '<$1>');
    html = html.replace(/<\/(h1|h2|h3|h4|table|thead|tbody|tr|th|td|pre|code)><br>/g, '</$1>');
    html = html.replace(/<li>(.*?)<\/li><br>/g, '<li>$1</li>');
    
    return html;
}

// Helpers
function escapeHtml(text) {
    const div = document.createElement("div");
    div.innerText = text;
    return div.innerHTML;
}
