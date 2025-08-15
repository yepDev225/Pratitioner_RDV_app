
const get_roles = async()=>{
    try {
    const resp = await fetch("http://127.0.0.1:8000/roles")
    const data = await resp.json()
    if(!resp.ok){
        throw new Error("erreur de recuperation des roles")}
    let options = ``
    data.forEach(element => {
        options += `<option value="${element}">${element}</option>`
    });
    document.getElementById('role').innerHTML = options
} catch (error) {
    console.error(error)
}
}

get_roles()
