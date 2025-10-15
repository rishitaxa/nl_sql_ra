document.addEventListener('DOMContentLoaded', function() {
    const queryInput = document.getElementById('queryInput');
    const convertBtn = document.getElementById('convertBtn');
    const loading = document.getElementById('loading');
    const error = document.getElementById('error');
    const sqlOutput = document.getElementById('sqlOutput');
    const algebraOutput = document.getElementById('algebraOutput');
    const copySqlBtn = document.getElementById('copySqlBtn');
    const copyAlgebraBtn = document.getElementById('copyAlgebraBtn');

    convertBtn.addEventListener('click', convertQuery);

    queryInput.addEventListener('keypress', function(e) {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            convertQuery();
        }
    });

    copySqlBtn.addEventListener('click', function() {
        copyToClipboard(sqlOutput.textContent, 'SQL query');
    });

    copyAlgebraBtn.addEventListener('click', function() {
        copyToClipboard(algebraOutput.textContent, 'Relational Algebra');
    });

    async function convertQuery() {
        const query = queryInput.value.trim();

        if (!query) {
            showError('Please enter a query');
            return;
        }

        convertBtn.disabled = true;
        loading.classList.remove('hidden');
        error.classList.add('hidden');
        sqlOutput.innerHTML = '<p class="placeholder">Processing...</p>';
        algebraOutput.innerHTML = '<p class="placeholder">Processing...</p>';
        copySqlBtn.classList.add('hidden');
        copyAlgebraBtn.classList.add('hidden');

        try {
            const response = await fetch('/convert', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ query: query })
            });

            const data = await response.json();

            if (!response.ok) {
                throw new Error(data.error || 'Failed to convert query');
            }

            if (data.success) {
                sqlOutput.textContent = data.sql;
                algebraOutput.textContent = data.relational_algebra;
                copySqlBtn.classList.remove('hidden');
                copyAlgebraBtn.classList.remove('hidden');
            } else {
                throw new Error(data.error || 'Conversion failed');
            }

        } catch (err) {
            showError(err.message);
            sqlOutput.innerHTML = '<p class="placeholder">An error occurred</p>';
            algebraOutput.innerHTML = '<p class="placeholder">An error occurred</p>';
        } finally {
            loading.classList.add('hidden');
            convertBtn.disabled = false;
        }
    }

    function showError(message) {
        error.textContent = message;
        error.classList.remove('hidden');
    }

    function copyToClipboard(text, label) {
        navigator.clipboard.writeText(text).then(function() {
            alert(label + ' copied to clipboard!');
        }).catch(function(err) {
            alert('Failed to copy: ' + err);
        });
    }
});
