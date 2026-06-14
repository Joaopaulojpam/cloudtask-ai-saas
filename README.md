<div align="center">
  <h1>CloudTask AI SaaS</h1>
  <p><b>Projeto final da disciplina <i>Computação em Nuvem</i> — N-CPU / UNINTER.</b></p>
  <p>Um SaaS de gerenciamento de tarefas desenvolvido em <b>Python + FastAPI</b>, com deploy completo em arquitetura Cloud e containers.</p>
</div>

<p align="center">
  <a href="https://www.python.org/" title="Python"><img src="https://github.com/get-icon/geticon/raw/master/icons/python.svg" alt="Python" height="21px"></a>
  +
  <a href="https://fastapi.tiangolo.com/" title="FastAPI"><img src="https://github.com/get-icon/geticon/raw/master/icons/fastapi.svg" alt="FastAPI" height="21px"></a>
  +
  <a href="https://www.docker.com/" title="Docker"><img src="https://github.com/get-icon/geticon/raw/master/icons/docker-icon.svg" alt="Docker" height="21px"></a>
  +
  <a href="https://www.postgresql.org/" title="PostgreSQL"><img src="https://github.com/get-icon/geticon/raw/master/icons/postgresql.svg" alt="PostgreSQL" height="21px"></a>
  +
  <a href="https://kubernetes.io/" title="Kubernetes"><img src="https://github.com/get-icon/geticon/raw/master/icons/kubernetes.svg" alt="Kubernetes" height="21px"></a>
  +
  <a href="https://aws.amazon.com/" title="AWS"><img src="https://github.com/get-icon/geticon/raw/master/icons/aws.svg" alt="AWS" height="21px"></a>
</p>

## Descrição

Este repositório contém a entrega do **projeto prático da disciplina Computação em Nuvem** do curso de Análise e Desenvolvimento de Sistemas (ADS), UNINTER.

O objetivo deste projeto foi construir um **SaaS de gerenciamento de tarefas (CloudTask AI SaaS)**, aplicando na prática os conceitos de nuvem, conteinerização e orquestração exigidos na ementa da disciplina.

## Funcionalidades Implementadas

O projeto atende a todos os requisitos mínimos e tecnologias obrigatórias solicitadas pelo professor:

- [x] **API REST funcionando**: Construída com Python 3.11+ e FastAPI.
- [x] **Persistência em banco SQL**: Integração com banco PostgreSQL rodando em container Docker via SQLAlchemy.
- [x] **CRUD de tarefas**: Implementado com schema completo e persistência.
- [x] **Status e prioridades**: Adicionados ao modelo de tarefas.
- [x] **Cadastro de usuários / Login**: Rota de autenticação implementada utilizando os padrões de segurança do FastAPI (OAuth2).
- [x] **Upload de arquivos**: Rota de upload de arquivos implementada e integrada com **AWS S3 / Data Lake** utilizando a biblioteca `boto3`.
- [x] **AWS Academy**: Deploy da imagem Docker realizado com sucesso no Amazon ECR.
- [x] **Containers Docker**: Aplicação totalmente conteinerizada com `Dockerfile` e `docker-compose.yml`.
- [x] **Kubernetes**: Arquivos de manifestos (Deployment e Service) criados na pasta `k8s/` e infraestrutura validada.
- [x] **Integração Contínua (Bônus)**: Pipeline completo de CI/CD automatizado via **GitHub Actions**, subindo a imagem automaticamente para o ECR da AWS Academy.

## Arquitetura do Projeto

- **Linguagem:** Python 3.11+
- **Framework Web:** FastAPI
- **Banco SQL:** PostgreSQL (via Docker)
- **Object storage:** Amazon S3
- **Containers:** Docker + Docker Compose
- **Orquestração:** Kubernetes
- **Registry:** Amazon ECR
- **CI/CD:** GitHub Actions

## Como executar o projeto localmente

```bash
# Clone este repositório
git clone https://github.com/Joaopaulojpam/cloudtask-ai-saas.git
cd cloudtask-ai-saas

# Suba os containers da API e do Banco de Dados PostgreSQL
docker-compose up -d --build

# Acesse a documentação Swagger da API no navegador
http://localhost:8000/docs
```

## Desenvolvedor

- **João Paulo (Joaopaulojpam)** - Aluno de ADS (UNINTER)

Este projeto foi desenvolvido como requisito avaliativo para a disciplina de Computação em Nuvem.
