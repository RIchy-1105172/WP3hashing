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

function updateUser(userId) {
    let inputValue = document.getElementById("Ausername").value
    console.log(inputValue)
    let xhr = new XMLHttpRequest();

    xhr.open("POST", "/beheerder/change_user", true);
    console.log(xhr.responseText);
    xhr.setRequestHeader('Content-type', 'application/json');
    xhr.onreadystatechange = function () {
        if (xhr.readyState == 4 && xhr.status == 200) {
            document.getElementById('response').innerText = 'Username updated!';
        }
    };
    xhr.send(JSON.stringify({id: userId, input_value: inputValue}));
}
