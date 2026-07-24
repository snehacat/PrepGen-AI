// Handle input type switching and PDF name display
const inputTypeRadios = document.querySelectorAll('input[name="input_type"]');
const topicSection = document.getElementById('topicSection');
const textSection = document.getElementById('textSection');
const pdfSection = document.getElementById('pdfSection');
const pdfFileInput = document.getElementById('pdf_file');
const pdfNameText = document.getElementById('pdfNameText');

inputTypeRadios.forEach(radio => {
    radio.addEventListener('change', function() {
        topicSection.style.display = 'none';
        textSection.style.display = 'none';
        pdfSection.style.display = 'none';
        
        if (this.value === 'topic') {
            topicSection.style.display = 'block';
        } else if (this.value === 'text') {
            textSection.style.display = 'block';
        } else if (this.value === 'pdf') {
            pdfSection.style.display = 'block';
        }
    });
});

pdfFileInput.addEventListener('change', function() {
    if (this.files && this.files[0]) {
        pdfNameText.innerHTML = `<i class="fa-solid fa-file-circle-check" style="color: var(--success);"></i> Selected: <strong>${this.files[0].name}</strong>`;
    } else {
        pdfNameText.innerText = "Drag & drop your PDF or click to browse";
    }
});

// Interactive Tab Switching
const tabButtons = document.querySelectorAll('.tab-btn');
const tabPanels = document.querySelectorAll('.tab-panel');

tabButtons.forEach(button => {
    button.addEventListener('click', function() {
        tabButtons.forEach(btn => btn.classList.remove('active'));
        tabPanels.forEach(panel => panel.classList.remove('active'));
        
        this.classList.add('active');
        const targetTabId = this.getAttribute('data-tab');
        document.getElementById(targetTabId).classList.add('active');
    });
});

// Star Rating click actions
const stars = document.querySelectorAll('.star-icon');
let currentRating = 0;

stars.forEach(star => {
    star.addEventListener('click', function() {
        const ratingVal = parseInt(this.getAttribute('data-val'));
        currentRating = ratingVal;
        
        stars.forEach(s => {
            const val = parseInt(s.getAttribute('data-val'));
            if (val <= ratingVal) {
                s.classList.add('active');
            } else {
                s.classList.remove('active');
            }
        });
    });
});

// Copy prompt clipboard helper
const btnCopyPrompt = document.getElementById('btnCopyPrompt');
const promptOutput = document.getElementById('promptOutput');

btnCopyPrompt.addEventListener('click', async function() {
    try {
        await navigator.clipboard.writeText(promptOutput.textContent);
        const originalText = btnCopyPrompt.innerHTML;
        btnCopyPrompt.innerHTML = '<i class="fa-solid fa-check"></i> Copied!';
        btnCopyPrompt.style.backgroundColor = 'var(--success)';
        
        setTimeout(() => {
            btnCopyPrompt.innerHTML = originalText;
            btnCopyPrompt.style.backgroundColor = 'var(--border-dark)';
        }, 2000);
    } catch (err) {
        console.error('Failed to copy text: ', err);
    }
});

// Simple Helper to parse Markdown-like syntax for the output viewer
function parseMarkdown(text) {
    let html = text
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;");
        
    // Format headers
    html = html.replace(/^(?:###|#)\s+(.*)$/gmi, '<h3>$1</h3>');
    html = html.replace(/^(?:##)\s+(.*)$/gmi, '<h3>$1</h3>');
    
    // Bold tags
    html = html.replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>');
    
    // Convert lines beginning with numbers or bullet dashes
    const lines = html.split('\n');
    const formattedLines = lines.map(line => {
        const trimmed = line.trim();
        if (trimmed.startsWith('-') || trimmed.startsWith('*')) {
            return `• ${trimmed.substring(1).trim()}`;
        }
        return line;
    });
    
    return formattedLines.join('\n');
}

// Coordinate 7-step pipeline animations
function sleep(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

async function runPipelineVisual(targetStepId) {
    const steps = [
        'step_input',
        'step_prompt',
        'step_role',
        'step_constraints',
        'step_sending',
        'step_generating',
        'step_completed'
    ];
    
    const targetIdx = steps.indexOf(targetStepId);
    
    for (let i = 0; i <= targetIdx; i++) {
        const stepElement = document.getElementById(steps[i]);
        if (stepElement) {
            stepElement.classList.add('active');
            if (i < targetIdx) {
                stepElement.classList.add('completed');
                const indicator = stepElement.querySelector('.step-indicator');
                if (indicator && !indicator.querySelector('.fa-check')) {
                    indicator.innerHTML = '<i class="fa-solid fa-check"></i>';
                }
            }
        }
    }
}

function resetPipelineVisuals() {
    const steps = [
        'step_input',
        'step_prompt',
        'step_role',
        'step_constraints',
        'step_sending',
        'step_generating',
        'step_completed'
    ];
    
    steps.forEach((step, idx) => {
        const el = document.getElementById(step);
        el.classList.remove('active', 'completed');
        const indicator = el.querySelector('.step-indicator');
        
        // Restore default icons
        const defaultIcons = [
            '<i class="fa-solid fa-keyboard"></i>',
            '<i class="fa-solid fa-code"></i>',
            '<i class="fa-solid fa-user-ninja"></i>',
            '<i class="fa-solid fa-shield-halved"></i>',
            '<i class="fa-solid fa-paper-plane"></i>',
            '<i class="fa-solid fa-spinner fa-spin"></i>',
            '<i class="fa-solid fa-circle-check"></i>'
        ];
        indicator.innerHTML = defaultIcons[idx];
    });
}

// Main generation triggers
const questionForm = document.getElementById('questionForm');
const generateBtn = document.getElementById('generateBtn');
const pipelineCard = document.getElementById('pipelineCard');
const resultsSection = document.getElementById('resultsSection');
const errorMessage = document.getElementById('errorMessage');
const errorText = document.getElementById('errorText');
const questionsOutput = document.getElementById('questionsOutput');

let currentQuestionsText = '';
let currentParams = {};

async function executeGeneration(isRegenerating = false) {
    // Hide previous output layers
    resultsSection.style.display = 'none';
    errorMessage.style.display = 'none';
    
    // Prepare pipeline card
    resetPipelineVisuals();
    pipelineCard.style.display = 'block';
    generateBtn.disabled = true;
    
    // Gather form payload
    const formData = new FormData(questionForm);
    if (isRegenerating) {
        formData.append('regenerate', 'true');
    }
    
    currentParams = {
        question_type: formData.get('question_type'),
        difficulty: formData.get('difficulty'),
        num_questions: formData.get('num_questions'),
        input_type: formData.get('input_type'),
        custom_instructions: formData.get('custom_instructions')
    };

    try {
        // Step 1: Input
        await runPipelineVisual('step_input');
        await sleep(600);
        
        // Step 2: Prompt Builder
        await runPipelineVisual('step_prompt');
        await sleep(600);
        
        // Step 3: Role Assignment
        await runPipelineVisual('step_role');
        await sleep(500);
        
        // Step 4: Constraints Added
        await runPipelineVisual('step_constraints');
        await sleep(500);
        
        // Step 5: Sending
        await runPipelineVisual('step_sending');
        await sleep(400);
        
        // Step 6: Generating
        await runPipelineVisual('step_generating');
        
        // Post actual fetch request
        const response = await fetch('/generate', {
            method: 'POST',
            body: formData
        });
        
        const data = await response.json();
        
        if (data.error) {
            throw new Error(data.error);
        }
        
        // Step 7: Completed
        await runPipelineVisual('step_completed');
        await sleep(600);
        
        // Load data into DOM
        currentQuestionsText = data.questions;
        
        // Render Questions
        questionsOutput.innerHTML = parseMarkdown(data.questions);
        
        // Load Metrics
        document.getElementById('metricSource').innerText = data.input_source;
        document.getElementById('metricType').innerText = currentParams.question_type.toUpperCase();
        document.getElementById('metricDifficulty').innerText = currentParams.difficulty.toUpperCase();
        document.getElementById('metricCount').innerText = currentParams.num_questions;
        document.getElementById('metricTime').innerText = `${data.generation_time}s`;
        
        // Load Prompt Score Circle
        const scoreCircle = document.getElementById('scoreCircle');
        const scoreVal = document.getElementById('scoreVal');
        const scoreExplanation = document.getElementById('scoreExplanation');
        
        scoreCircle.style.setProperty('--score-deg', data.prompt_score.score * 3.6);
        scoreVal.innerText = data.prompt_score.score;
        scoreExplanation.innerText = data.prompt_score.explanation;
        
        // Load Prompt Tab Data
        promptOutput.textContent = data.prompt;
        
        // Load Prompt Component Blocks (Separating system/user inputs)
        document.getElementById('compSystem').innerText = data.prompt_components.system_prompt;
        document.getElementById('compParams').innerText = data.prompt_components.user_parameters;
        document.getElementById('compInstructions').innerText = data.prompt_components.user_instructions;
        document.getElementById('compFinal').innerText = data.prompt_components.final_prompt;
        
        // Load How Prompt Was Built nodes
        document.getElementById('constSystem').innerText = data.prompt_structure.role;
        document.getElementById('constSelections').innerText = data.prompt_components.user_parameters;
        document.getElementById('constInstructions').innerText = data.prompt_components.user_instructions;
        document.getElementById('constFinal').innerText = data.prompt_components.final_prompt;
        
        // Load Prompt Analysis Tab
        document.getElementById('analysisType').innerText = data.prompt_analysis.type;
        document.getElementById('analysisRole').innerText = data.prompt_analysis.role;
        document.getElementById('analysisPurpose').innerText = data.prompt_analysis.purpose;
        document.getElementById('analysisContext').innerText = data.prompt_analysis.context;
        document.getElementById('analysisConstraints').innerText = data.prompt_analysis.constraints;
        document.getElementById('analysisFormat').innerText = data.prompt_analysis.output_format;
        document.getElementById('analysisExpected').innerText = data.prompt_analysis.expected_output;
        document.getElementById('analysisRationale').innerText = data.prompt_analysis.rationale;
        document.getElementById('analysisInfluence').innerText = data.prompt_analysis.user_influence;
        
        // Load Visual Structure Tab Nodes
        document.getElementById('nodeRole').innerText = data.prompt_structure.role;
        document.getElementById('nodeTask').innerText = data.prompt_structure.task;
        document.getElementById('nodeContext').innerText = data.prompt_structure.context;
        document.getElementById('nodeConstraints').innerText = data.prompt_structure.constraints;
        document.getElementById('nodeOutput').innerText = data.prompt_structure.output_format;
        
        // Reveal results section
        resultsSection.style.display = 'block';
        resultsSection.scrollIntoView({ behavior: 'smooth' });
        
        // Reset Feedback
        resetFeedbackForm();
        
    } catch (error) {
        errorText.textContent = error.message;
        errorMessage.style.display = 'block';
        errorMessage.scrollIntoView({ behavior: 'smooth' });
    } finally {
        pipelineCard.style.display = 'none';
        generateBtn.disabled = false;
    }
}

questionForm.addEventListener('submit', function(e) {
    e.preventDefault();
    executeGeneration(false);
});

// Regenerate feature trigger
const regenerateBtn = document.getElementById('regenerateBtn');
regenerateBtn.addEventListener('click', function() {
    executeGeneration(true);
});

// Download TXT client-side
const downloadTxtBtn = document.getElementById('downloadTxtBtn');
downloadTxtBtn.addEventListener('click', function() {
    if (!currentQuestionsText) return;
    
    const blob = new Blob([currentQuestionsText], { type: 'text/plain;charset=utf-8' });
    const url = URL.createObjectURL(blob);
    const link = document.createElement('a');
    link.href = url;
    link.download = `prepgen_${currentParams.question_type}_${currentParams.difficulty}.txt`;
    link.click();
    URL.revokeObjectURL(url);
});

// Download PDF using html2pdf.js CDN
const downloadPdfBtn = document.getElementById('downloadPdfBtn');
downloadPdfBtn.addEventListener('click', function() {
    if (!currentQuestionsText) return;
    
    // Temporarily apply white theme styling to the questions container to export a clean PDF
    const tempContainer = document.createElement('div');
    tempContainer.style.padding = '30px';
    tempContainer.style.color = '#1e293b';
    tempContainer.style.fontFamily = "'Outfit', sans-serif";
    tempContainer.style.backgroundColor = '#ffffff';
    tempContainer.style.fontSize = '12pt';
    tempContainer.style.lineHeight = '1.6';
    
    // Add Header Information
    const titleHeader = document.createElement('div');
    titleHeader.innerHTML = `
        <h1 style="color:#8b5cf6; margin-bottom:5px; font-size: 24px; border-bottom: 2px solid #8b5cf6; padding-bottom: 10px;">PrepGen AI Generated Assessment</h1>
        <table style="width: 100%; font-size: 10pt; color: #64748b; margin-bottom: 20px;">
            <tr>
                <td><strong>Source:</strong> ${document.getElementById('metricSource').innerText}</td>
                <td><strong>Type:</strong> ${currentParams.question_type.toUpperCase()}</td>
                <td><strong>Difficulty:</strong> ${currentParams.difficulty.toUpperCase()}</td>
                <td><strong>Questions:</strong> ${currentParams.num_questions}</td>
            </tr>
        </table>
    `;
    tempContainer.appendChild(titleHeader);
    
    // Add Questions HTML
    const contentDiv = document.createElement('div');
    contentDiv.innerHTML = questionsOutput.innerHTML;
    
    // Format headers specifically for PDF
    const headers = contentDiv.querySelectorAll('h3');
    headers.forEach(h => {
        h.style.color = '#8b5cf6';
        h.style.borderBottom = '1px solid #e2e8f0';
        h.style.paddingBottom = '4px';
        h.style.marginTop = '20px';
        h.style.fontSize = '14pt';
    });
    
    tempContainer.appendChild(contentDiv);
    
    const opt = {
        margin: [0.5, 0.5, 0.5, 0.5],
        filename: `prepgen_${currentParams.question_type}_${currentParams.difficulty}.pdf`,
        image: { type: 'jpeg', quality: 0.98 },
        html2canvas: { scale: 2, useCORS: true },
        jsPDF: { unit: 'in', format: 'letter', orientation: 'portrait' }
    };
    
    html2pdf().set(opt).from(tempContainer).save();
});

// Interactive Feedback Submit
const submitFeedbackBtn = document.getElementById('submitFeedbackBtn');
const feedbackMessage = document.getElementById('feedbackMessage');
const chkAccurate = document.getElementById('chk_accurate');
const chkHelpful = document.getElementById('chk_helpful');
const chkNeedsImp = document.getElementById('chk_needs_imp');

function resetFeedbackForm() {
    currentRating = 0;
    stars.forEach(s => s.classList.remove('active'));
    chkAccurate.checked = false;
    chkHelpful.checked = false;
    chkNeedsImp.checked = false;
    
    submitFeedbackBtn.disabled = false;
    chkAccurate.disabled = false;
    chkHelpful.disabled = false;
    chkNeedsImp.disabled = false;
    feedbackMessage.style.display = 'none';
}

submitFeedbackBtn.addEventListener('click', async function() {
    if (currentRating === 0) {
        alert("Please select a star rating first.");
        return;
    }
    
    submitFeedbackBtn.disabled = true;
    chkAccurate.disabled = true;
    chkHelpful.disabled = true;
    chkNeedsImp.disabled = true;
    
    const payload = {
        question_type: currentParams.question_type,
        difficulty: currentParams.difficulty,
        rating: currentRating,
        accurate: chkAccurate.checked,
        helpful: chkHelpful.checked,
        needs_improvement: chkNeedsImp.checked
    };
    
    try {
        const response = await fetch('/feedback', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(payload)
        });
        
        const data = await response.json();
        if (data.success) {
            feedbackMessage.style.display = 'block';
        } else {
            submitFeedbackBtn.disabled = false;
            chkAccurate.disabled = false;
            chkHelpful.disabled = false;
            chkNeedsImp.disabled = false;
            alert("Error submitting feedback: " + data.error);
        }
    } catch (err) {
        submitFeedbackBtn.disabled = false;
        chkAccurate.disabled = false;
        chkHelpful.disabled = false;
        chkNeedsImp.disabled = false;
        console.error("Error submitting feedback: ", err);
    }
});
