# Live no Instagram com os anúncios passando (OBS)

(conta Zuleide, 05/12/2026)

Limite: no máximo 4 horas por live. Para alcance melhor, apareça na webcam num cantinho.

## 1. Instalar o OBS (uma vez só)
1. Acesse **obsproject.com**, baixe a versão para Windows e instale (avançar, avançar, concluir).
2. Na primeira abertura, o assistente pergunta o uso: escolha **"Otimizar para transmissão"** e clique em Avançar.

## 2. Deixar o OBS em formato vertical (uma vez só)
1. **Arquivo → Configurações → Vídeo**.
2. Resolução base: **1080x1920**. Resolução de saída: **1080x1920**. FPS: **30**.
3. **Saída** → Taxa de bits do vídeo: **4000 kbps**. Áudio: **128**.
4. Clique em OK.

## 3. Colocar os anúncios para rodar
1. Em **Fontes** (embaixo, no meio), clique em **+** e depois em **Fonte de mídia**. Dê o nome "Anúncios" e clique em OK.
2. Clique em **Procurar** e escolha o vídeo dos anúncios.
3. Marque **Repetir**, desmarque "Desativar quando não estiver visível" e clique em OK.
4. Se o vídeo não ocupar a tela, clique nele com o botão direito, depois **Transformar → Ajustar à tela**.
5. Opcional: clique em **+**, depois **Dispositivo de captura de vídeo** (sua webcam), e arraste para um canto.

## 4. Pegar a chave da live no Instagram (toda vez)
1. No computador, entre em **instagram.com** com a conta.
2. Clique em **Criar (+)** e depois em **Vídeo ao vivo**.
3. Escreva o título, escolha o público e clique em **Avançar**.
4. Aparecem o **URL da transmissão** e a **Chave de transmissão**. Copie os dois. A chave muda a cada live e não deve ser mandada para ninguém.

## 5. Ligar a transmissão
1. No OBS: **Configurações → Transmissão → Serviço: Personalizado**.
2. Cole o **URL** no campo Servidor e a **Chave** no campo Chave de transmissão. Clique em OK.
3. Clique em **Iniciar transmissão** (canto inferior direito).
4. Volte ao Instagram, espere a prévia aparecer e clique em **Transmitir ao vivo**.

## 6. Encerrar
1. No Instagram, clique em **Encerrar vídeo ao vivo**.
2. No OBS, clique em **Parar transmissão**.

## Problemas comuns
- **Tela preta na prévia:** confira se clicou em "Iniciar transmissão" no OBS.
- **Vídeo deitado ou com faixas pretas:** volte ao passo 2 (1080x1920) e faça "Ajustar à tela".
- **Travando:** baixe a taxa de bits para 2500 e use internet por cabo.
