// Endereço da API (back-end Flask rodando localmente)
const API_URL = 'http://127.0.0.1:5000';

// Nomes amigáveis dos campos, para as mensagens de erro de validação
const NOMES_CAMPOS = { idade: 'Idade', imc: 'IMC', filhos: 'Número de filhos', fumante: 'Fumante' };

/*
  --------------------------------------------------------------------------------------
  Envia os dados do formulário para a rota POST /predicao e devolve a resposta da API
  --------------------------------------------------------------------------------------
*/
const postPredicao = async () => {
  const formData = new FormData();

  const idade = document.querySelector('#idade').value;
  formData.append('idade', idade);

  const imc = document.querySelector('#imc').value;
  formData.append('imc', imc);

  const filhos = document.querySelector('#filhos').value;
  formData.append('filhos', filhos);

  const fumante = document.querySelector('input[name="fumante"]:checked').value;
  formData.append('fumante', fumante);

  const resposta = await fetch(`${API_URL}/predicao`, { method: 'post', body: formData });
  return { status: resposta.status, corpo: await resposta.json() };
};

/*
  --------------------------------------------------------------------------------------
  Exibe o resultado da predição ou as mensagens de erro de validação
  --------------------------------------------------------------------------------------
*/
const mostrarResultado = ({ status, corpo }) => {
  const resultado = document.getElementById('resultado');
  resultado.hidden = false;

  if (status === 200) {
    resultado.className = `card resultado ${corpo.alto_custo ? 'alto-custo' : 'nao-alto-custo'}`;
    resultado.innerHTML = `Resultado da predição:<br><strong>${corpo.resultado}</strong>`;
    return;
  }

  // Erro 422: a API devolve a lista de campos inválidos (validação Pydantic)
  resultado.className = 'card resultado erro';
  const erros = Array.isArray(corpo)
    ? corpo.map((erro) => `${NOMES_CAMPOS[erro.loc[0]] || erro.loc[0]}: valor inválido ou fora da faixa permitida`)
    : ['Não foi possível obter a predição. Verifique se o back-end está rodando e veja o console (F12).'];
  resultado.innerHTML = `<strong>Verifique os dados</strong><ul>${erros.map((e) => `<li>${e}</li>`).join('')}</ul>`;
};

/*
  --------------------------------------------------------------------------------------
  Trata o envio do formulário
  --------------------------------------------------------------------------------------
*/
const prever = async (evento) => {
  evento.preventDefault();
  const botao = document.getElementById('btnPrever');
  botao.disabled = true;
  try {
    mostrarResultado(await postPredicao());
  } catch (erro) {
    mostrarResultado({ status: 0, corpo: null });
    console.error('Erro ao chamar a API:', erro);
  } finally {
    botao.disabled = false;
  }
};

document.getElementById('formPredicao').addEventListener('submit', prever);
