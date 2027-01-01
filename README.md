<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:161d25,50:222c37,100:313d4b&height=230&section=header&text=cn-hop-by-hop&fontSize=54&fontColor=3dd1f0&fontAlignY=40&desc=Computer%20Networks%20Lab%20%E2%80%94%20One%20Hop%20at%20a%20Time&descSize=18&descAlignY=63&descColor=e6eef3&animation=fadeIn&fontFamily=Georgia" alt="cn-hop-by-hop banner"/>

<br/>

![Tools](https://img.shields.io/badge/Tools-Packet%20Tracer%20%7C%20Wireshark%20%7C%20Python-3dd1f0?style=for-the-badge&labelColor=161d25)
![Focus](https://img.shields.io/badge/Focus-Computer%20Networks-e6eef3?style=for-the-badge&labelColor=161d25)
![Semester](https://img.shields.io/badge/Semester-4%20%C2%B7%20Fall%202026-5f7083?style=for-the-badge&labelColor=161d25)
![Status](https://img.shields.io/badge/Status-🔨%20Actively%20Growing-3dd1f0?style=for-the-badge&labelColor=161d25)

> *"Be conservative in what you do, be liberal in what you accept from others."*
> — **Jon Postel**, RFC 793 *(the rule the whole internet quietly runs on)*

<br/>

</div>

---

## ◈ What Lives Here

Every lab from my Computer Networks course, saved as the actual network I built: **Cisco Packet Tracer topologies**, **Wireshark captures**, and the **CLI commands** behind each configuration. Topologies, DHCP, subnetting, VLSM, packet analysis, and web, mail and DNS servers and many more, all in one place.

A packet never travels the whole path in one jump. It goes **hop by hop**, and each device only decides the next step. This repo follows the same idea: one hop of the course at a time, from a single cable between two PCs to servers answering requests.

Not archived. Every lab that lands gets added the week it's understood, not the week it's due.

---

## ◈ Vault Structure

```
cn-hop-by-hop/
│
├── 🕸️ 01_topologies/
|       ├── bus.pkt
|       ├── distributed_bus.pkt
|       ├── distributed_star.pkt
|       ├── hybrid.pkt
|       ├── point_to_point.pkt
|       └── star.pkt
│
├── 📡 02_router_and_dhcp/
|       ├── router_config/
|       |   ├── router_config.pkt
|       |   └── router_config.txt
|       |
|       └── dhcp_config/
|           ├── dhcp_config.pkt
|           └── dhcp_config.txt
|
├── 🧮 03_ip_addressing/
|       ├── subnetting/
|       |   ├── subnetting.pkt
|       |   └── subnetting.txt
|       |
|       └── vlsm/   
|           ├── vlsm.pkt
|           └── vlsm.txt
|
├── 🔬 04_packet_analysis/
|       ├── http_basic_get/
|       |   ├── http_basic_get.pcapng
|       |   └── http_basic_get_answers.txt
|       |
|       ├── http_conditional_get/
|       |   ├── http_conditional_get.pcapng
|       |   └── http_conditional_get_answers.txt
|       |
|       ├── http_long_document/
|       |   ├── http_long_document.pcapng
|       |   └── http_long_document_answers.txt
|       |
|       └── http_embedded_objects/
|           ├── http_embedded_objects.pcapng
|           └── http_embedded_objects_answers.txt
|
├── 🖥️ 05_application_layer/
|       ├── web_server/
|       |   ├── web_server.pkt
|       |   └── web_server.txt
|       |
|       ├── mail_server/
|       |   ├── mail_server.pkt
|       |   └── mail_server.txt
|       |
|       └── dns_server/
|           ├── dns_server.pkt
|           └── dns_server.txt
|
└── 🔌 06_socket_programming/
        ├── udp/
        |   ├── 01_basic_working/
        |   |   ├── basic_client.py
        |   |   └── basic_server.py
        |   |
        |   ├── 02_continuous_working/
        |   |   ├── continuous_client.py
        |   |   └── continuous_server.py
        |   |
        |   ├── 03_char_counting/
        |   |   ├── char_count_client.py
        |   |   └── char_count_server.py
        |   |
        |   ├── 04_echoing/
        |   |   ├── echo_client.py
        |   |   └── echo_server.py
        |   |
        |   └── 05_chatting/
        |       ├── chat_client.py
        |       └── chat_server.py
        |
        └── tcp/
            ├── 01_basic_working/
            |   ├── basic_client.py
            |   └── basic_server.py
            |
            ├── 02_continuous_working/
            |   ├── continuous_client.py
            |   └── continuous_server.py
            |
            ├── 03_chatting/
            |   ├── chat_client.py
            |   └── chat_server.py
            |
            ├── 04_vowel_counting/
            |   ├── word_vowel_client.py
            |   └── word_vowel_server.py
            |
            └── 05_calculator/
                ├── calculator_client.py
                └── calculator_server.py
```

> Folders appear as the labs happen. Names above are the plan. A concept only gets its own subfolder once a second lab needs it.

---

## ◈ Chapter Breakdown

<details>
<summary><b>🕸️ 01 — Topologies &nbsp;|&nbsp; Six Ways to Wire the Same Idea</b></summary>
<br/>

| Topology | What It Shows |
|---|---|
| **Point-to-Point** | A direct link between exactly two devices |
| **Bus** | Devices sharing a single backbone |
| **Distributed Bus** | Multiple bus segments joined together |
| **Distributed Star** | Several stars linked together through their central devices |
| **Star** | Every device connected to one central switch |
| **Hybrid** | A mix of the above in one network |

> *Every later lab sits on top of one of these shapes.*
</details>

<details>
<summary><b>📡 02 — Router &amp; DHCP &nbsp;|&nbsp; Networks That Configure Themselves</b></summary>
<br/>

| Concept | What It Shows |
|---|---|
| **Router Configuration** | Interface setup, addressing, and connecting networks |
| **DHCP** | A router handing out addresses automatically instead of static assignment |

> *The first time the network does the addressing instead of me.*
</details>

<details>
<summary><b>🧮 03 — IP Addressing &nbsp;|&nbsp; Carving Up the Address Space</b></summary>
<br/>

| Concept | What It Shows |
|---|---|
| **Subnetting** | Splitting a network using one fixed subnet mask, implemented on a router |
| **VLSM** | Variable-length subnet masks to fit each subnet to its real size, implemented on a router |

> *Same network, two philosophies: one mask for everyone, or a mask sized to fit each subnet.*
</details>

<details>
<summary><b>🔬 04 — Packet Analysis &nbsp;|&nbsp; Where the Diagram Becomes Bytes</b></summary>
<br/>

| Concept | What It Shows |
|---|---|
| **Header Reading** | Capturing traffic in Wireshark and reading the basic protocol headers |

> *The one lab where the network stops being a drawing and starts being data.*
</details>

<details>
<summary><b>🖥️ 05 — Application Layer &nbsp;|&nbsp; Everything Underneath Finally Pays Off</b></summary>
<br/>

| Concept | What It Shows |
|---|---|
| **Web Server (HTTP/HTTPS)** | A web server on a fixed IP serving a page to DHCP-configured PCs through a router |
| **Mail Server (SMTP/POP3)** | A mail server on a fixed IP letting users on DHCP-configured PCs send and receive email |
| **DNS Server** | A DNS server on a fixed IP resolving names for DHCP-configured PCs, with the DNS address handed out by DHCP |

> *Every layer from the earlier labs has a reason to exist here.*
</details>

<details>
<summary><b>🔌 06 — Socket Programming &nbsp;|&nbsp; Where the Code Meets the Wire</b></summary>
<br/>

<details>
<summary><b>📨 UDP Sockets &nbsp;|&nbsp; No Handshake, Just Datagrams</b></summary>
<br/>

| Task | What It Shows |
|---|---|
| **Basic Working** | A client sends a lowercase message and the server returns it in uppercase |
| **Continuous Working** | The client keeps sending messages until the user types `exit` |
| **Char Counting** | The server replies with the number of characters in each message |
| **Echoing** | The server returns each message and logs the client's address |
| **Chatting** | The server answers with a fixed sequence of replies and shuts down at the end |

> *Each message travels on its own, with no connection set up first (`sendto` / `recvfrom`).*
</details>

<details>
<summary><b>🔗 TCP Sockets &nbsp;|&nbsp; A Connection First, Then the Conversation</b></summary>
<br/>

| Task | What It Shows |
|---|---|
| **Basic Working** | A client connects, sends a lowercase message, receives it in uppercase, and the connection closes |
| **Continuous Working** | One connection stays open while messages flow until the user types `exit` |
| **Chatting** | The server answers five messages with a fixed sequence of replies and ends with a goodbye |
| **Vowel Counting** | The server receives a sentence and returns its total words and total vowels |
| **Calculator** | The client sends an arithmetic expression and the server computes and returns the result |

> *The client and server agree on a connection before any data flows (`connect` / `accept` / `send` / `recv`).*
</details>

> *Same client–server idea, two very different promises about delivery.*
</details>

**Coming up:** whatever the rest of the course covers. This section gets updated as labs land.

---

## ◈ The Route

```
C:\> tracert cn-hop-by-hop

Tracing the course, one hop at a time:

  1   01_topologies              star · bus · point-to-point · hybrid
  2   02_router_and_dhcp         router configuration · DHCP
  3   03_ip_addressing           subnetting · VLSM
  4   04_packet_analysis         Wireshark header reading
  5   05_application_layer       web · mail · DNS servers
  6   06_socket_programming      udp · tcp
  7      *        *        *     Request timed out.

Trace not complete.
```

Hop 7 is the next lab. It hasn't answered yet.

---

## ◈ What the Configs Look Like

Where a lab involved CLI work, a `.txt` sits next to the `.pkt` with a header listing the devices and the commands entered on each. A `.pkt` only stores the final state, so the `.txt` records how it got there. Example from the DHCP lab:

```
Router(config)# ip dhcp excluded-address 192.168.1.1
Router(config)# ip dhcp pool Vlan1
Router(dhcp-config)# network 192.168.1.0 255.255.255.0
Router(dhcp-config)# default-router 192.168.1.1
```

---

## ◈ How to Explore

```bash
git clone https://github.com/MuhammadAhmadHamim/cn-hop-by-hop.git
cd cn-hop-by-hop
```

- **`.pkt` files** open in [Cisco Packet Tracer](https://www.netacad.com/courses/packet-tracer) (built with version `9.0.1.858`). A free Cisco Networking Academy account is needed to download it.
- **`.pcapng` files** open in [Wireshark](https://www.wireshark.org/).
- **`.txt` files** are plain text and readable right here on GitHub.
- **`.py` files** run with Python 3 (see *Running the socket labs* below).

Open a `.pkt`, click any router, and check the **CLI** tab (`show running-config`) to see the finished setup. The matching `.txt` shows the commands that built it.

---

## ◈ Running the socket labs

Needs Python 3 only. The `socket` module is in the standard library, so there is nothing to install.

Each task is a server/client pair. Open **two terminals** in the task's folder:

```bash
# Terminal 1: start the server first
python basic_server.py

# Terminal 2: then run the client
python basic_client.py
```

Both sides use `localhost`. The port is set at the top of each file and matches between the server and client of a task: UDP uses `1202`, and TCP uses `1201`, `1204`, or `1207` depending on the task.

Example session (UDP, task 1):

```
Enter your message (lowercase): hello network
Original Message: hello network
Modified Message: HELLO NETWORK
```

---

## ◈ Skills Being Forged

<div align="center">

![](https://img.shields.io/badge/Tool-Cisco_Packet_Tracer-3dd1f0?style=flat-square&logo=cisco&logoColor=white)
![](https://img.shields.io/badge/CLI-Cisco_IOS-5f7083?style=flat-square&logo=cisco&logoColor=white)
![](https://img.shields.io/badge/Design-Network_Topologies-3dd1f0?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Services-DHCP-3dd1f0?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Addressing-Subnetting-e6eef3?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Addressing-VLSM-5f7083?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Tool-Wireshark-e6eef3?style=flat-square&logo=wireshark&logoColor=white)
![](https://img.shields.io/badge/Analysis-Packet_Headers-5f7083?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Services-Web-e6eef3?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Services-Mail-e6eef3?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Services-DNS-e6eef3?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Language-Python-e6eef3?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Sockets-UDP-e6eef3?style=flat-square&logoColor=white)
![](https://img.shields.io/badge/Sockets-TCP-e6eef3?style=flat-square&logoColor=white)

</div>

---

## ◈ A Note on This Work

This repo holds everything I learned in the course, not just a final project. Some labs are small and some are large, and they sit side by side because each one was a hop toward understanding how data actually moves.

---

<div align="center">

<img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:313d4b,50:222c37,100:161d25&height=120&section=footer&animation=fadeIn" alt="footer"/>

*One hop at a time. TTL not yet exceeded.*

</div>
