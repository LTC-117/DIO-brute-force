# 01 — Configuração do Ambiente de Laboratório

Este guia descreve como montar um laboratório isolado no **VirtualBox** com **Kali Linux** e **Metasploitable 2** (que já inclui **FTP**, **Samba/SMB** e a aplicação **DVWA**), garantindo que os testes fiquem totalmente contidos em uma rede interna.

---

## 1. Pré-requisitos

- **VirtualBox** instalado no sistema anfitrião (*host*).
- Imagem ou VM do **Kali Linux** (com `medusa`, `nmap`, `enum4linux`, `smbclient` e `ftp`).
- Imagem da VM **Metasploitable 2** (sistema intencionalmente vulnerável para treinamento).
- Pelo menos **8 GB de RAM** livres no host (recomendado: 2 GB–4 GB para Kali, 512 MB–1 GB para Metasploitable 2).

---

## 2. Configurando a Rede *Host-Only* no VirtualBox

A rede **Host-Only** permite comunicação entre as VMs e o host sem que a máquina vulnerável (**Metasploitable 2**) fique acessível pela rede local física ou pela internet.

1. No VirtualBox, abra **Arquivo → Ferramentas → Gerenciador de Redes** (ou *Host Network Manager*).
2. Crie ou selecione a interface **`vboxnet0`**.
3. Configure o endereço IPv4 da interface do host como `192.168.56.1` e máscara `255.255.255.0`.
4. Na aba **Servidor DHCP**, confirme se está habilitado (ex.: faixa `192.168.56.101` a `192.168.56.254`).
5. Nas configurações de **Rede** de **ambas** as VMs:
   - **Adaptador 1:** conectado em **Placa de rede exclusiva de hospedeiro (*Host-Only Adapter*)**, selecionando `vboxnet0`.
   - **Metasploitable 2:** mantenha **apenas** o adaptador *Host-Only* ativo (nunca use *Bridge* em uma VM intencionalmente vulnerável).
   - **Kali Linux (opcional):** só ative temporariamente um Adaptador 2 em modo *NAT* caso precise instalar ou atualizar pacotes (`sudo apt update`).

> [!WARNING]
> Nunca conecte o **Metasploitable 2** em modo *Bridged* na sua rede doméstica ou corporativa. Ele possui dezenas de serviços vulneráveis por padrão.

---

## 3. Verificando os IPs das Máquinas

### No Metasploitable 2

1. Faça login com as credenciais padrão do laboratório (`msfadmin` / `msfadmin`).
2. Execute:

```bash
ip addr show
# ou, em sistemas mais antigos:
ifconfig
```

Anote o endereço da interface ligada à rede `192.168.56.0/24` (ex.: `192.168.56.102`).

### No Kali Linux

```bash
ip -br addr
ping -c 4 192.168.56.102
```

Se houver resposta do `ping`, a comunicação básica entre as VMs está funcionando.

---

## 4. Verificando Ferramentas no Kali Linux

```bash
which medusa nmap enum4linux smbclient ftp curl
```

Caso alguma ferramenta não esteja presente:

```bash
sudo apt update && sudo apt install -y medusa nmap enum4linux smbclient ftp curl
```

Para listar os módulos suportados pelo Medusa (incluindo `ftp`, `web-form` e `smbnt`):

```bash
medusa -d
```

---

## 5. Reconhecimento Inicial com Nmap

Execute uma varredura direcionada apenas para o IP do laboratório para confirmar que os serviços alvo estão ativos:

```bash
nmap -sV -p 21,80,139,445 192.168.56.102
```

Portas esperadas no Metasploitable 2:

| Porta | Protocolo | Serviço Esperado |
| --- | --- | --- |
| `21/tcp` | FTP | `vsftpd 2.3.4` |
| `80/tcp` | HTTP | Apache (`http://192.168.56.102/dvwa/`) |
| `139/tcp` | NetBIOS/SMB | Samba |
| `445/tcp` | SMB | Samba |

---

## 6. Preparando a DVWA

1. No navegador do Kali Linux, acesse `http://192.168.56.102/dvwa/`.
2. Caso seja o primeiro acesso e apareça erro de banco, clique em **Create / Reset Database** no menu lateral (ou acesse `/dvwa/setup.php`).
3. Faça login com as credenciais padrão do laboratório (`admin` / `password`).
4. Acesse **DVWA Security** e configure o nível para **`low`** para o primeiro teste.
5. Em estudos posteriores, compare o comportamento nos níveis **`medium`**, **`high`** e **`impossible`** para entender como atrasos, tokens anti-CSRF e *prepared statements* dificultam ataques automatizados.

---

## 7. Criando *Snapshots*

Antes de iniciar os testes, crie um **Snapshot** de cada VM no VirtualBox (ex.: `limpo-pos-config`). Assim, se alguma configuração for alterada durante o laboratório, é possível restaurar o estado inicial em segundos.
