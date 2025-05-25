
const produto = 'l de 20'

switch (produto) {
  case 'cerveja':
    console.log('cerveja custa 4 reais');
    break;
  case 'l de 20':
  case 'flor de 20':
    console.log('l de 20 e flor custam 20 reais boy.');
    break;
  default:
    console.log('desculpe, não temos o produto desejado');
}