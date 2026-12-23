---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Ping.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Ping.html"
source_sha256: 0ec4db72d52b11a3270d92c408d173441233c9e538862f64311ca0c393a645c8
---

# Ping

class in
UnityEngine

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Ping any given IP address (given in dot notation).

The ping operation is asynchronous and a ping object can be polled for status using [Ping.isDone](Ping-isDone.md).
When a response is received it is in [Ping.time](Ping-time.md).  
  
**Windows Store Apps**: A stream socket is used to mimic ping functionality, it will try to open a connection to specified IP address using port 80. For this to work correctly, InternetClient capability must be enabled in Package.appxmanifest.  
  
**Android**: ICMP sockets are used for ping operation if they're available, otherwise Unity spawns a child process **/system/bin/ping** for ping operations. To check if ICMP sockets are available, you need to read the contents for **/proc/sys/net/ipv4/ping**\_**group**\_**range**. If ICMP sockets are available, this file should contain an entry for **0 2147483647**.

### Properties

| Property | Description |
| --- | --- |
| [ip](Ping-ip.md) | The IP target of the ping. |
| [isDone](Ping-isDone.md) | Has the ping function completed? |
| [time](Ping-time.md) | This property contains the ping time result in milliseconds after isDone returns true. |

### Constructors

| Constructor | Description |
| --- | --- |
| [Ping](Ping-ctor.md) | Perform a ping to the supplied target IP address. |
