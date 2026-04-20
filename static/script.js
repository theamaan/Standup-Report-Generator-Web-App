// DOM Elements
const transcriptInput = document.getElementById('transcript');
const processBtn = document.getElementById('processBtn');
const clearBtn = document.getElementById('clearBtn');
const errorMessage = document.getElementById('errorMessage');
const loadingState = document.getElementById('loadingState');
const resultsSection = document.getElementById('resultsSection');
const speakersContainer = document.getElementById('speakersContainer');
const actionItemsContainer = document.getElementById('actionItemsContainer');
const actionItemsList = document.getElementById('actionItemsList');
const summaryContainer = document.getElementById('summaryContainer');
const summaryText = document.getElementById('summaryText');
const copyBtn = document.getElementById('copyBtn');
const copyConfirmation = document.getElementById('copyConfirmation');

// Event Listeners
processBtn.addEventListener('click', handleProcess);
clearBtn.addEventListener('click', handleClear);
copyBtn.addEventListener('click', handleCopy);

/**
 * Handle transcript processing
 */
async function handleProcess() {
    const transcript = transcriptInput.value.trim();

    // Validation
    if (!transcript) {
        showError('Please paste a transcript before processing.');
        return;
    }

    if (transcript.length < 20) {
        showError('Transcript is too short. Please provide more content.');
        return;
    }

    // Hide previous results and errors
    hideError();
    resultsSection.style.display = 'none';

    // Show loading state
    loadingState.style.display = 'block';
    processBtn.disabled = true;

    try {
        // Call backend API
        const response = await fetch('/process', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                transcript: transcript
            })
        });

        const result = await response.json();

        if (!response.ok || !result.success) {
            throw new Error(result.error || 'Failed to process transcript');
        }

        // Display results
        displayReport(result.data);
        resultsSection.style.display = 'block';

    } catch (error) {
        showError(`Error: ${error.message}`);
    } finally {
        loadingState.style.display = 'none';
        processBtn.disabled = false;
    }
}

/**
 * Display the formatted report
 */
function displayReport(report) {
    // Clear previous results
    speakersContainer.innerHTML = '';
    actionItemsList.innerHTML = '';
    summaryText.textContent = '';

    // Display speakers
    const speakers = report.speakers || [];
    if (speakers.length > 0) {
        speakers.forEach(speaker => {
            const card = createSpeakerCard(speaker);
            speakersContainer.appendChild(card);
        });
    }

    // Display action items
    const actionItems = report.action_items || [];
    if (actionItems.length > 0) {
        actionItemsContainer.style.display = 'block';
        actionItemsList.innerHTML = actionItems
            .map(item => `<li>${escapeHtml(item)}</li>`)
            .join('');
    } else {
        actionItemsContainer.style.display = 'none';
    }

    // Display summary
    const summary = report.summary || '';
    if (summary) {
        summaryContainer.style.display = 'block';
        summaryText.textContent = summary;
    } else {
        summaryContainer.style.display = 'none';
    }
}

/**
 * Create a speaker card element
 */
function createSpeakerCard(speaker) {
    const card = document.createElement('div');
    card.className = 'speaker-card';

    const name = document.createElement('div');
    name.className = 'speaker-name';
    name.innerHTML = `
        <span class="speaker-number">${speaker.number}</span>
        ${escapeHtml(speaker.name)}
    `;

    const details = document.createElement('div');
    details.className = 'speaker-details';

    // Yesterday
    const yesterday = document.createElement('div');
    yesterday.className = 'detail-item';
    yesterday.innerHTML = `
        <div class="detail-label">Yesterday</div>
        <div class="detail-content">${escapeHtml(speaker.yesterday)}</div>
    `;

    // Today
    const today = document.createElement('div');
    today.className = 'detail-item';
    today.innerHTML = `
        <div class="detail-label">Today</div>
        <div class="detail-content">${escapeHtml(speaker.today)}</div>
    `;

    // Blockers
    const blockers = document.createElement('div');
    blockers.className = 'detail-item';
    blockers.innerHTML = `
        <div class="detail-label">Blockers</div>
        <div class="detail-content">${escapeHtml(speaker.blockers)}</div>
    `;

    details.appendChild(yesterday);
    details.appendChild(today);
    details.appendChild(blockers);

    card.appendChild(name);
    card.appendChild(details);

    return card;
}

/**
 * Handle clear button click
 */
function handleClear() {
    transcriptInput.value = '';
    resultsSection.style.display = 'none';
    hideError();
    transcriptInput.focus();
}

/**
 * Handle copy button click - copy report to clipboard
 */
function handleCopy() {
    const reportText = generateReportText();
    
    navigator.clipboard.writeText(reportText).then(() => {
        // Show confirmation message
        copyConfirmation.style.display = 'block';
        setTimeout(() => {
            copyConfirmation.style.display = 'none';
        }, 3000);
    }).catch(err => {
        showError('Failed to copy report to clipboard');
        console.error('Copy failed:', err);
    });
}

/**
 * Generate plain text version of the report for copying
 */
function generateReportText() {
    let text = 'DAILY STANDUP REPORT\n';
    text += '='.repeat(50) + '\n\n';

    // Speakers
    const speakers = document.querySelectorAll('.speaker-card');
    speakers.forEach((card, idx) => {
        const name = card.querySelector('.speaker-name').textContent.trim();
        const yesterday = card.querySelectorAll('.detail-content')[0].textContent.trim();
        const today = card.querySelectorAll('.detail-content')[1].textContent.trim();
        const blockers = card.querySelectorAll('.detail-content')[2].textContent.trim();

        text += `${idx + 1}. ${name}\n`;
        text += `  Yesterday: ${yesterday}\n`;
        text += `  Today: ${today}\n`;
        text += `  Blockers: ${blockers}\n\n`;
    });

    // Action Items
    const actionItems = document.querySelectorAll('.action-items-list li');
    if (actionItems.length > 0) {
        text += '\n' + '='.repeat(50) + '\n';
        text += 'KEY ACTION ITEMS\n';
        text += '='.repeat(50) + '\n';
        actionItems.forEach(item => {
            text += `• ${item.textContent.trim()}\n`;
        });
    }

    // Summary
    const summaryEl = document.getElementById('summaryText');
    if (summaryEl && summaryEl.textContent) {
        text += '\n' + '='.repeat(50) + '\n';
        text += 'SUMMARY\n';
        text += '='.repeat(50) + '\n';
        text += summaryEl.textContent + '\n';
    }

    return text;
}

/**
 * Show error message
 */
function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
    errorMessage.scrollIntoView({ behavior: 'smooth', block: 'nearest' });
}

/**
 * Hide error message
 */
function hideError() {
    errorMessage.style.display = 'none';
    errorMessage.textContent = '';
}

/**
 * Escape HTML special characters to prevent XSS
 */
function escapeHtml(text) {
    const map = {
        '&': '&amp;',
        '<': '&lt;',
        '>': '&gt;',
        '"': '&quot;',
        "'": '&#039;'
    };
    return text.replace(/[&<>"']/g, m => map[m]);
}

// Focus on textarea when page loads
window.addEventListener('load', () => {
    transcriptInput.focus();
});
