document.addEventListener('DOMContentLoaded', function () {
    const goedkeurenButtons = document.querySelectorAll('.goedkeuren');
    goedkeurenButtons.forEach(button => {
        button.addEventListener('click', function () {
            const onderzoek_id = this.getAttribute('data-onderzoek-id');
            const object_type = this.getAttribute('data-type');
            console.log('Goedkeuren button clicked, onderzoek_id:', onderzoek_id);

            fetch(`/beheerder/update_status/${onderzoek_id}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({status: 8, object_type: object_type}),
            })
                .then(res => {
                    console.log('Response status:', res.status);
                    return res.json();
                })
                .then(data => {
                    console.log('Response data:', data);
                    if (data.success) {
                        location.reload();
                    } else {
                        alert('Failed to change status');
                    }
                })
                .catch((err) => console.log('Error:', err));
        });
    });

    // Handle "afkeuren" buttons
    const afkeurenButtons = document.querySelectorAll('.afkeuren'); // Select all buttons with the class 'afkeuren'
    afkeurenButtons.forEach(button => {
        button.addEventListener('click', function () {
            const onderzoek_id = this.getAttribute('data-onderzoek-id');
            const object_type = this.getAttribute('data-type');
            console.log(object_type);
            console.log('Afkeuren button clicked, onderzoek_id:', onderzoek_id);

            fetch(`/beheerder/update_status/${onderzoek_id}`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({status: 9, object_type: object_type})
            })
                .then(res => {
                    console.log('Response status:', res.status);
                    return res.json();
                })
                .then(data => {
                    console.log('Response data:', data);
                    if (data.success) {
                        location.reload();
                    } else {
                        alert('Failed to change status');
                    }
                })
                .catch((err) => console.log('Error:', err));
        });
    });
});

function updateUser(userId, button) {
    let columnType = button.getAttribute("data-column-type");
    let value = button.getAttribute("data-input-value");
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
    fetch(`/beheerder/update_status/${onderzoek_id}`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({status: newStatus})
    })
        .then(res => {
            console.log('Response status:', res.status);
            return res.json();
        })
        .then(data => {
            console.log('Response data:', data);
            if (data.success) {
                location.reload();
            } else {
                alert('Failed to change status');
            }
        })
        .catch((err) => console.log('Error:', err));
    xhr.send(JSON.stringify({onderzoek_status: newStatus}));
}

function getStatusName(status_id) {
    let xhr = new XMLHttpRequest();
    xhr.open("POST", `/beheerder/get_status`, true);
    xhr.setRequestHeader('Content-type', 'application/json');
    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            let response = JSON.parse(xhr.responseText);
            let statusName = response.status_naam;
            let onderzoek_status_beschrijving = response.status_beschrijving;
            if (statusName && onderzoek_status_beschrijving) {
                document.getElementById('onderzoek_status').innerText = statusName;
                document.getElementById('onderzoek_status_beschrijving').innerText = onderzoek_status_beschrijving;
                console.log('changed status: ' + statusName);
            } else {
                console.error('Status description not found for status ID:', status_id);
            }
        }
    };
    xhr.send(JSON.stringify({status_id: status_id}));
}

function filterOnderzoeken() {
    let locatieId = document.getElementById('filter-locatie').value;
    let doelgroepId = document.getElementById('filter-beperking').value;
    let statusId = document.getElementById('filter-status').value;
    let filters = {
        locatie_id: locatieId,
        doelgroep_id: doelgroepId,
        status_id: statusId
    };

    let xhr = new XMLHttpRequest();
    xhr.open("POST", `/beheerder/filter_onderzoeken`, true);
    xhr.setRequestHeader('Content-type', 'application/json');
    xhr.onreadystatechange = function () {
        if (xhr.readyState === 4 && xhr.status === 200) {
            let onderzoeken = JSON.parse(xhr.responseText);
            updateOnderzoekenList(onderzoeken);
        }
    };
    xhr.send(JSON.stringify(filters));
}

function updateOnderzoekenList(onderzoeken) {
    let onderzoekenList = document.getElementById('dynamic-onderzoek')
    if (onderzoeken.length > 0) {
        onderzoekenList.innerHTML = '';
        onderzoeken.forEach(onderzoek => {
            let div = document.createElement('div');
            div.classList.add('card-body', 'card-onderzoek');
            div.innerHTML = `
            <div class="card-left">
                <h3>${onderzoek.beperking_naam}</h3>
                <p>${onderzoek.beschrijving}</p>
                <h6>${onderzoek.organisatie_naam}</h6>
            </div>
            <div class="card-right">
                <a href="/beheerder/onderzoek/${onderzoek.id}">details</a>
                <h5>${onderzoek.doelgroep_leeftijd_van} - ${onderzoek.doelgroep_leeftijd_tot} <i class="fa-regular fa-user"></i></h5>
                <h5>
                    ${onderzoek.type_beperking_id === 1 ? 'auditief <i class="fa-regular fa-file-audio"></i>' :
                onderzoek.type_beperking_id === 2 ? 'visueel <i class="fa-regular fa-eye"></i>' :
                    onderzoek.type_beperking_id === 3 ? 'motorisch <i class="fa-regular fa-hand"></i>' :
                        onderzoek.type_beperking_id === 4 ? 'cognitief <i class="fa-regular fa-comment"></i>' : ''}
                </h5>
                <h5>${onderzoek.stad}</h5>  
                <h5>${onderzoek.datum_vanaf} open</h5><h5>${onderzoek.datum_tot} dicht</h5>
            </div>
            <div class="card-bottom">
                ${onderzoek.status_onderzoek_id === 3 ? '<button id="goedkeuren" data-onderzoek-id="' + onderzoek.id + '">goedkeuren</button>' : ''}
                <p>status: ${onderzoek.status}</p>
                ${onderzoek.status_onderzoek_id === 3 ? '<button id="afkeuren" data-onderzoek-id="' + onderzoek.id + '">afwijzen</button>' : ''}
            </div>
        `;
            onderzoekenList.appendChild(div);
        });
    } else {
        onderzoekenList.innerHTML = '<p class="card-container">Geen onderzoeken, pas filters aan als mogelijk</p>';
    }
}

const makeAdminButton = document.getElementById("makeAdmin");
if (makeAdminButton) {
    makeAdminButton.addEventListener("click", function () {
        let userID = this.getAttribute("data-user-id");

        // Fetch the latest is_admin status from the server
        fetch(`/beheerder/get_user/${userID}`)
            .then(response => response.json())
            .then(data => {
                let isAdmin = data.is_admin;

                // Toggle the is_admin value
                let newState = !isAdmin;

                let xhr = new XMLHttpRequest();
                xhr.open("POST", `/beheerder/make_admin`, true);
                xhr.setRequestHeader('Content-type', 'application/json');
                xhr.onreadystatechange = function () {
                    if (xhr.readyState === 4 && xhr.status === 200) {
                        document.getElementById("adminShower").innerText = newState ? "beheerder" : "controle";
                        document.getElementById("makeAdmin").innerText = newState ? "Remove Admin" : "Make Admin";
                    } else if (xhr.readyState === 4) {
                        console.error("Failed to update admin status");
                    }
                };
                xhr.send(JSON.stringify({user_id: userID, is_admin: newState}));
            })
            .catch(err => console.error("Error fetching user data:", err));
    });
} else {
    console.error("Element with id 'makeAdmin' not found.");
}

document.addEventListener("DOMContentLoaded", () => {
    const hamburger = document.getElementById("hamburger");
    const hamburgerContent = document.querySelector(".hamburger-content");

    hamburger.addEventListener("click", () => {
        hamburgerContent.classList.toggle("active");
        console.log("Toggled!");
    });
});



