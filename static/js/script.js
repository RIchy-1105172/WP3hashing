document.addEventListener('DOMContentLoaded', function () {
    const button = document.getElementById('goedkeuren')
    if (button) {
        button.addEventListener('click', function () {
            const onderzoek_id = this.getAttribute('data-onderzoek-id')
            console.log('onderzoek_id: ' + onderzoek_id)
            fetch(`/beheerder/change_status/${onderzoek_id}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({status: 4})
            })
                .then(res => res.json())
                .then(data => {
                    if (data.success) {
                        location.reload();
                    } else {
                        alert('Failed to change status')
                    }
                })
                .catch((err) => console.log('Error: ', err));
        })
    } else {
        console.log('Could not find id "goedkeuren"');
    }
});

document.addEventListener('DOMContentLoaded', function () {
    const button = document.getElementById('afkeuren')
    if (button) {
        button.addEventListener('click', function () {
            const onderzoek_id = this.getAttribute('data-onderzoek-id')
            console.log('onderzoek_id: ' + onderzoek_id)
            fetch(`/beheerder/change_status/${onderzoek_id}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({status: 6})
            })
                .then(res => res.json())
                .then(data => {
                    if (data.success) {
                        location.reload();
                    } else {
                        alert('Failed to change status')
                    }
                })
                .catch((err) => console.log('Error: ', err));
        })
    } else {
        console.log('Could not find id "afkeuren"');
    }
});

function updateUser(userId, button) {
    let columnType = button.getAttribute("data-column-type");
    let value = button.getAttribute("data-input-value")
    let inputValue = document.getElementById(value).value;

    let xhr = new XMLHttpRequest();

    xhr.open("POST", "/beheerder/change_user", true);
    xhr.setRequestHeader('Content-type', 'application/json');
    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            document.getElementById('response').innerText = columnType + ' veranderd naar ' + inputValue + '!';
        }
    };
    xhr.send(JSON.stringify({id: userId, column_type: columnType, input_value: inputValue}));
}

function updateStatus(onderzoek_id) {
    let xhr = new XMLHttpRequest();
    let newStatus = document.getElementById('change-status').value;
    xhr.open("POST", `/beheerder/update_status/${onderzoek_id}`, true);
    xhr.setRequestHeader('Content-type', 'application/json');
    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            getStatusName(newStatus);
        }
    }
    xhr.send(JSON.stringify({onderzoek_status: newStatus}))
}

function getStatusName(status_id) {
    let xhr = new XMLHttpRequest();
    xhr.open("POST", `/beheerder/get_status`, true);
    xhr.setRequestHeader('Content-type', 'application/json');
    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            let response = JSON.parse(xhr.responseText);
            let statusName = response.status_naam;
            let onderzoek_status_beschrijving = response.status_beschrijving
            if (statusName && onderzoek_status_beschrijving) {
                document.getElementById('onderzoek_status').innerText = statusName;
                document.getElementById('onderzoek_status_beschrijving').innerText = onderzoek_status_beschrijving;
                console.log('changed status: ' + statusName);
            } else {
                console.error('Status description not found for status ID:', statusId);
            }
        }
    }
    xhr.send(JSON.stringify({ status_id: status_id }));
}