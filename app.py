<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <link rel="stylesheet" href="style.css">
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Compêndio de Hyrule</title>
    <style>
        body {
            background: #0b1d2a;
            color: #e0f7ff;
            font-family: sans-serif;
            margin: 24px;
        }
        
        h1 { color: #4fd1ff; }

        
        .card {
            background: #112636;
            border-radius: 8px;
            padding: 16px;
            margin: 12px 0;
            border: 2px solid #4fd1ff; /* cor padrão */
        }

        .card h2 {
            margin-top: 0;
        }

        /* Cores por Categoria */
        .monstros { border-color: #C82838; }
        .monstros h2 { color: #ff5c6c; }

        .materiais { border-color: #38B868; }
        .materiais h2 { color: #5ce68d; }

        .armas { border-color: #1CA8E8; }
        .armas h2 { color: #4fd1ff; }
    </style>
</head>
<body>
    <h1>Compêndio de Hyrule</h1>

    <nav class="menu">
        <a href="/monstros" class="link_monstros">Monstros</a>
        <a href="#materiais" class="link-materiais">Materiais</a>
        <a href="#armas" class="link-armas">Armas</a>
    </nav>
    
    <div id="monstros" class="card monstros">
        <img src="Hinox.png" alt="Red Hinox">
        <h2>Hinox</h2>
        <p><strong>HP:</strong> 600</p>
        <p><strong>Categoria:</strong> Monstros</p>
        <p><strong>Resumo:</strong> Gigantes ciclopes que costumam dormir profundamente e carregam armas amarradas no pescoço; seu único olho é o ponto fraco.</p>
    </div>

    <div class="card monstros">
        <img src="Lynel.png" alt="Red-Maned Lynel">
        <h2>Lynel</h2>
        <p><strong>HP:</strong> 2.000</p>
        <p><strong>Categoria:</strong> Monstros</p>
        <p><strong>Resumo:</strong> Monstros centauros extremamente agressivos e inteligentes que dominam armas pesadas, escudos e arcos elementais.</p>
    </div>

    <div class="card monstros">
        <img src="Guardian Stalker.png" alt="Guardian Stalker">
        <h2>Guardian Stalker</h2>
        <p><strong>HP:</strong> 1.500</p>
        <p><strong>Categoria:</strong> Monstros</p>
        <p><strong>Resumo:</strong> Arma ancestral Sheikah de seis pernas capaz de disparar lasers devastadores; cortar suas pernas reduz sua mobilidade.</p>
    </div>

    <!-- Seção Materiais (note o id="materiais" no primeiro card) -->
    <div id="materiais" class="card materiais">
        <img src="Hearty Durian.png" alt="Hearty Durian">
        <h2>Hearty Durian</h2>
        <p><strong>Categoria:</strong> Fruta / Ingrediente Culinário</p>
        <p><strong>Efeito Culinário:</strong> Restaura toda a vida e concede corações extras temporários (+4 corações por unidade cozida).</p>
        <p><strong>Resumo:</strong> Fruta espinhosa de aroma forte muito valorizada na culinária de Hyrule por garantir recuperação total de energia.</p>
    </div>

    <div class="card materiais">
        <img src="Silent Princess.png" alt="Silent Princess">
        <h2>Silent Princess</h2>
        <p><strong>Categoria:</strong> Flor / Material de Aprimoramento</p>
        <p><strong>Efeito Culinário:</strong> Aumenta o nível de furtividade (Stealth) quando cozida.</p>
        <p><strong>Resumo:</strong> Flor rara e ameaçada que só cresce na natureza; usada pelas Great Fairies para aprimorar conjuntos como o Champion's Tunic.</p>
    </div>

    
    <div id="armas" class="card armas">
        <img src="Master Sword.png" alt="Master Sword">
        <h2>Master Sword</h2>
        <p><strong>Poder de Ataque:</strong> 30 (60 perto de Malícia)</p>
        <p><strong>Categoria:</strong> Armas</p>
        <p><strong>Resumo:</strong> A lendária espada que sela a escuridão; exige pelo menos 13 corações permanentes para ser retirada do pedestal.</p>
    </div>

    <div class="card armas">
        <img src="Savage Lynel Sword.png" alt="Savage Lynel Sword">
        <h2>Savage Lynel Sword</h2>
        <p><strong>Poder de Ataque:</strong> 58</p>
        <p><strong>Categoria:</strong> Armas</p>
        <p><strong>Resumo:</strong> Espada pesada e brutal forjada pelos Lynels mais poderosos, capaz de cortar armaduras com facilidade.</p>
    </div>
</body>
</html>
