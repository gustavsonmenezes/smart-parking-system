# app.py - API do Estacionamento Inteligente com Interface Web
from flask import Flask, request, jsonify
from flask_cors import CORS
from datetime import datetime
import json
import os

app = Flask(__name__)
CORS(app)

# Criar pasta data se não existir
if not os.path.exists('data'):
    os.makedirs('data')

ARQUIVO_HISTORICO = 'data/historico.json'

ultimo_status = {
    'vagas': 0,
    'status': 'DESCONHECIDO',
    'horario': '',
    'ultima_atualizacao': ''
}

def carregar_historico():
    try:
        with open(ARQUIVO_HISTORICO, 'r') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def salvar_historico(historico):
    with open(ARQUIVO_HISTORICO, 'w') as f:
        json.dump(historico, f, indent=2)

PAGINA_WEB = """<!DOCTYPE html><html lang=\"pt-BR\"><head><meta charset=\"UTF-8\"><meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\"><title>Estacionamento Inteligente</title><style>*{margin:0;padding:0;box-sizing:border-box}body{font-family:'Segoe UI',Tahoma,Geneva,Verdana,sans-serif;background:linear-gradient(135deg,#667eea 0%,#764ba2 100%);min-height:100vh;display:flex;justify-content:center;align-items:center;padding:20px}.container{background:white;border-radius:20px;padding:40px;box-shadow:0 20px 60px rgba(0,0,0,0.3);max-width:700px;width:100%}.header{text-align:center;margin-bottom:30px}.header h1{font-size:2.2em;color:#333;margin-bottom:5px}.header .subtitle{color:#666;font-size:1em}.header .status-badge{display:inline-block;padding:5px 20px;border-radius:20px;font-weight:bold;font-size:0.9em;margin-top:10px}.badge-online{background:#d4edda;color:#28a745}.badge-offline{background:#f8d7da;color:#dc3545}.main-status{background:#f8f9fa;border-radius:15px;padding:30px;text-align:center;margin-bottom:20px;transition:all 0.5s ease;border:3px solid #dee2e6}.main-status.livre{background:#d4edda;border-color:#28a745}.main-status.lotado{background:#f8d7da;border-color:#dc3545}.main-status.aguardando{background:#fff3cd;border-color:#ffc107}.main-status .vagas-number{font-size:4.5em;font-weight:bold;color:#333;line-height:1}.main-status .vagas-label{font-size:1.2em;color:#555;margin:5px 0}.main-status .status-text{font-size:1.5em;font-weight:bold;margin-top:10px}.main-status.livre .status-text{color:#28a745}.main-status.lotado .status-text{color:#dc3545}.main-status.aguardando .status-text{color:#ffc107}.progress-section{margin:20px 0}.progress-section .progress-labels{display:flex;justify-content:space-between;font-size:0.9em;color:#666;margin-bottom:5px}.progress-bar-container{width:100%;height:35px;background:#e9ecef;border-radius:10px;overflow:hidden;position:relative}.progress-bar{height:100%;background:linear-gradient(90deg,#28a745,#20c997);transition:width 0.8s ease;display:flex;align-items:center;justify-content:center;color:white;font-weight:bold;font-size:0.9em}.progress-bar.lotado{background:linear-gradient(90deg,#dc3545,#ff6b6b)}.progress-bar.aviso{background:linear-gradient(90deg,#ffc107,#ff9800);color:#333}.info-grid{display:grid;grid-template-columns:1fr 1fr;gap:15px;margin:20px 0}.info-card{background:#f8f9fa;border-radius:10px;padding:15px;text-align:center}.info-card .label{font-size:0.85em;color:#666;font-weight:500}.info-card .value{font-size:1.5em;font-weight:bold;color:#333;margin-top:5px}.info-card .value.green{color:#28a745}.info-card .value.red{color:#dc3545}.info-card .value.blue{color:#007bff}.info-card .value.orange{color:#ffc107}.update-info{text-align:center;color:#999;font-size:0.85em;margin-top:15px;padding:10px;background:#f8f9fa;border-radius:10px}.update-info .time{font-weight:bold;color:#333}.historico-section{margin-top:25px;border-top:2px solid #eee;padding-top:20px}.historico-section h3{color:#333;margin-bottom:15px;font-size:1.1em}.historico-lista{max-height:200px;overflow-y:auto}.historico-item{display:flex;justify-content:space-between;padding:8px 12px;background:#f8f9fa;margin-bottom:5px;border-radius:5px;font-size:0.9em}.historico-item .h-status{font-weight:bold}.historico-item .h-status.livre{color:#28a745}.historico-item .h-status.lotado{color:#dc3545}.footer{text-align:center;margin-top:20px;color:#999;font-size:0.8em}@media(max-width:600px){.container{padding:20px}.info-grid{grid-template-columns:1fr 1fr;gap:10px}.main-status .vagas-number{font-size:3.5em}}</style></head><body><div class=\"container\"><div class=\"header\"><h1>Estacionamento Inteligente</h1><p class=\"subtitle\">Monitoramento em Tempo Real</p><span class=\"status-badge badge-online\" id=\"conexaoBadge\">CONECTADO</span></div><div class=\"main-status aguardando\" id=\"mainStatus\"><div class=\"vagas-number\" id=\"vagasNumber\">--</div><div class=\"vagas-label\">VAGAS LIVRES</div><div class=\"status-text\" id=\"statusText\">AGUARDANDO DADOS...</div></div><div class=\"progress-section\"><div class=\"progress-labels\"><span>Livre</span><span id=\"percentualTexto\">0%</span><span>Ocupado</span></div><div class=\"progress-bar-container\"><div class=\"progress-bar\" id=\"progressBar\" style=\"width:0%;\">0%</div></div></div><div class=\"info-grid\"><div class=\"info-card\"><div class=\"label\">Total de Vagas</div><div class=\"value blue\" id=\"totalVagas\">5</div></div><div class=\"info-card\"><div class=\"label\">Vagas Ocupadas</div><div class=\"value red\" id=\"vagasOcupadas\">--</div></div><div class=\"info-card\"><div class=\"label\">Vagas Livres</div><div class=\"value green\" id=\"vagasLivres\">--</div></div><div class=\"info-card\"><div class=\"label\">Ultima Atualizacao</div><div class=\"value orange\" id=\"ultimaAtualizacao\" style=\"font-size:0.9em;\">--</div></div></div><div class=\"historico-section\"><h3>Historico de Movimentacoes</h3><div class=\"historico-lista\" id=\"historicoLista\"><div style=\"text-align:center;color:#999;padding:20px;\">Aguardando movimentacoes...</div></div></div><div class=\"update-info\">Atualizado em: <span class=\"time\" id=\"updateTime\">--:--:--</span><br>Horario do ESP32: <span class=\"time\" id=\"horarioESP32\">--</span></div><div class=\"footer\">API do Estacionamento Inteligente v1.0</div></div><script>const API_URL=window.location.origin+'/dados';const HISTORICO_URL=window.location.origin+'/historico';const TOTAL_VAGAS=5;let ultimoRegistro=null;function atualizarStatus(dados){const mainStatus=document.getElementById('mainStatus');const vagasNumber=document.getElementById('vagasNumber');const statusText=document.getElementById('statusText');const progressBar=document.getElementById('progressBar');const percentualTexto=document.getElementById('percentualTexto');const vagasOcupadas=document.getElementById('vagasOcupadas');const vagasLivres=document.getElementById('vagasLivres');const ultimaAtualizacao=document.getElementById('ultimaAtualizacao');const horarioESP32=document.getElementById('horarioESP32');const updateTime=document.getElementById('updateTime');if(dados.status==='sem_dados'||!dados.vagas&&dados.vagas!==0){mainStatus.className='main-status aguardando';vagasNumber.textContent='--';statusText.textContent='AGUARDANDO DADOS...';progressBar.style.width='0%';progressBar.textContent='0%';progressBar.className='progress-bar';vagasOcupadas.textContent='--';vagasLivres.textContent='--';ultimaAtualizacao.textContent='--';horarioESP32.textContent='--';return;}const vagas=dados.vagas;const ocupadas=TOTAL_VAGAS-vagas;const percentual=ocupadas/TOTAL_VAGAS*100;vagasNumber.textContent=vagas;vagasOcupadas.textContent=ocupadas;vagasLivres.textContent=vagas;document.getElementById('totalVagas').textContent=TOTAL_VAGAS;if(dados.horario){horarioESP32.textContent=dados.horario;}if(dados.ultima_atualizacao){const data=new Date(dados.ultima_atualizacao);ultimaAtualizacao.textContent=data.toLocaleString('pt-BR');}const agora=new Date();updateTime.textContent=agora.toLocaleTimeString('pt-BR');progressBar.style.width=percentual+'%';percentualTexto.textContent=Math.round(percentual)+'%';if(vagas>0){mainStatus.className='main-status livre';statusText.textContent='ESTACIONAMENTO LIVRE';if(vagas<=1){statusText.textContent='ULTIMA VAGA DISPONIVEL!';progressBar.className='progress-bar aviso';}else{progressBar.className='progress-bar';}progressBar.textContent=Math.round(percentual)+'%';}else{mainStatus.className='main-status lotado';statusText.textContent='ESTACIONAMENTO LOTADO!';progressBar.className='progress-bar lotado';progressBar.textContent='100%';}ultimoRegistro=dados;}function carregarHistorico(){fetch(HISTORICO_URL).then(response=>response.json()).then(data=>{const lista=document.getElementById('historicoLista');if(data.dados&&data.dados.length>0){const ultimos=data.dados.slice(-10).reverse();lista.innerHTML=ultimos.map(item=>{const statusClass=item.status==='LIVRE'?'livre':'lotado';return `<div class=\"historico-item\"><span>${item.horario||'--'}</span><span class=\"h-status ${statusClass}\">${item.status}</span><span>${item.vagas} vagas livres</span></div>`;}). join('');}else{lista.innerHTML=`<div style=\"text-align:center;color:#999;padding:20px;\">Nenhuma movimentacao registrada ainda.</div>`;}}).catch(error=>{console.error('Erro:',error);});}function buscarDados(){fetch(API_URL).then(response=>{if(!response.ok)throw new Error(`HTTP error! status: ${response.status}`);return response.json();}).then(data=>{document.getElementById('conexaoBadge').className='status-badge badge-online';document.getElementById('conexaoBadge').textContent='CONECTADO';atualizarStatus(data);carregarHistorico();}).catch(error=>{console.error('Erro:',error);document.getElementById('conexaoBadge').className='status-badge badge-offline';document.getElementById('conexaoBadge').textContent='DESCONECTADO';document.getElementById('mainStatus').className='main-status aguardando';document.getElementById('statusText').textContent='ERRO DE CONEXAO!';});}buscarDados();setInterval(buscarDados,2000);console.log('Monitoramento Iniciado!');</script></body></html>"""

@app.route('/', methods=['GET'])
def home():
    return PAGINA_WEB, 200, {'Content-Type': 'text/html; charset=utf-8'}

@app.route('/api', methods=['GET'])
def api_info():
    return jsonify({
        'nome': 'API Estacionamento Inteligente',
        'versao': '1.0.0',
        'endpoints': {
            '/': 'Interface Web',
            '/dados': 'POST - Enviar dados | GET - Ultimo status',
            '/historico': 'GET - Historico completo',
            '/status': 'GET - Status atual',
            '/vagas': 'GET - Numero de vagas livres',
            '/teste': 'GET - Testar API'
        }
    }), 200

@app.route('/dados', methods=['POST', 'GET'])
def dados():
    if request.method == 'POST':
        try:
            dados = request.json
            if not dados:
                return jsonify({'erro': 'Dados JSON invalidos'}), 400
            
            campos_necessarios = ['vagas', 'status', 'horario']
            for campo in campos_necessarios:
                if campo not in dados:
                    return jsonify({'erro': f'Campo "{campo}" e obrigatorio'}), 400
            
            global ultimo_status
            ultimo_status = {
                'vagas': dados['vagas'],
                'status': dados['status'],
                'horario': dados['horario'],
                'ultima_atualizacao': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            }
            
            historico = carregar_historico()
            historico.append(ultimo_status.copy())
            if len(historico) > 100:
                historico = historico[-100:]
            salvar_historico(historico)
            
            print(f"\n{'='*50}\nDADOS RECEBIDOS DO ESP32\n{'='*50}")
            print(f"Vagas livres: {dados['vagas']}")
            print(f"Status: {dados['status']}")
            print(f"Horario: {dados['horario']}")
            print(f"Recebido em: {ultimo_status['ultima_atualizacao']}")
            print(f"{'='*50}\n")
            
            return jsonify({
                'status': 'sucesso',
                'mensagem': 'Dados recebidos com sucesso!',
                'dados_recebidos': dados
            }), 200
        except Exception as e:
            print(f"Erro ao processar dados: {str(e)}")
            return jsonify({'erro': f'Erro interno: {str(e)}'}), 500
    else:
        if ultimo_status['vagas'] == 0 and ultimo_status['status'] == 'DESCONHECIDO':
            return jsonify({
                'status': 'sem_dados',
                'mensagem': 'Nenhum dado recebido ainda.'
            }), 200
        else:
            return jsonify(ultimo_status), 200

@app.route('/historico', methods=['GET'])
def historico():
    historico = carregar_historico()
    return jsonify({
        'total_registros': len(historico),
        'dados': historico
    }), 200

@app.route('/status', methods=['GET'])
def status():
    if ultimo_status['vagas'] == 0 and ultimo_status['status'] == 'DESCONHECIDO':
        return jsonify({
            'status': 'AGUARDANDO_DADOS',
            'mensagem': 'Nenhum dado recebido'
        }), 200
    
    return jsonify({
        'vagas_livres': ultimo_status['vagas'],
        'status': ultimo_status['status'],
        'horario': ultimo_status['horario']
    }), 200

@app.route('/vagas', methods=['GET'])
def vagas():
    if ultimo_status['vagas'] == 0 and ultimo_status['status'] == 'DESCONHECIDO':
        return jsonify({
            'vagas': 0,
            'status': 'AGUARDANDO_DADOS'
        }), 200
    
    return jsonify({
        'vagas_livres': ultimo_status['vagas'],
        'total_vagas': 5,
        'vagas_ocupadas': 5 - ultimo_status['vagas'],
        'status': ultimo_status['status']
    }), 200

@app.route('/teste', methods=['GET'])
def teste():
    return jsonify({
        'status': 'online',
        'timestamp': datetime.now().isoformat(),
        'mensagem': 'API do Estacionamento funcionando!'
    }), 200

if __name__ == '__main__':
    print("\n" + "="*50)
    print("API DO ESTACIONAMENTO INTELIGENTE")
    print("="*50)
    print(f"Iniciado em: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(f"Interface Web: http://localhost:5000")
    print(f"API: http://localhost:5000/api")
    print("\nEndpoints disponiveis:")
    print("   GET  /         - Interface Web")
    print("   POST /dados    - Receber dados do ESP32")
    print("   GET  /dados    - Consultar ultimo status")
    print("   GET  /historico - Ver historico")
    print("   GET  /status   - Status atual")
    print("   GET  /vagas    - Vagas livres")
    print("   GET  /teste    - Testar API")
    print("="*50 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=True)
