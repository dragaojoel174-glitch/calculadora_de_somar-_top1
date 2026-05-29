async function Calcular_Soma(){
    let numero1 = document.getElementById('numero_1');
    let numero2 = document.getElementById('numero_2');
    let textores= document.getElementById('resultado');

    let primero_numero = Number(numero1.value); 
    let segundo_numero = Number(numero2.value); 
    
    let resposta = await fetch('http://127.0.0.1:5000/calcular', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'

        },

        body: JSON.stringify({
            numero1: primero_numero,
            numero2: segundo_numero
        })
    });

    let resposta_vindo_do_python = await resposta.json();

    textores.innerText=' Resposta: ' + resposta_vindo_do_python.resultado_da_soma;
    
    Carregar_Historico();

}

async function Carregar_Historico() {
    let corpoTabela = document.getElementById('corpo-tabela');

    let resposta = await fetch('http://127.0.0.1:5000/historico');
    let lista_de_contas= await resposta.json();
    corpoTabela.innerHTML='';

    lista_de_contas.forEach(conta => {

        let linha=`
            <tr>
                <td>${conta.id}</td>
                <td>${conta.numero1}</td>
                <td>${conta.numero2}</td>
                <td>${conta.resultado}</td>
            </tr>
        `;

        corpoTabela.innerHTML += linha;
        
    });
    
}

window.onload = Carregar_Historico;