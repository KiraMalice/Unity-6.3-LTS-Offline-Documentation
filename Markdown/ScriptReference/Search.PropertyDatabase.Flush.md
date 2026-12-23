---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Search.PropertyDatabase.Flush.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Search.PropertyDatabase.Flush.html"
source_sha256: 5d52893bda45bb3960919ba7fd28d67da08b4dc1c13ac96f84943870bd77adef
---

# [PropertyDatabase](Search.PropertyDatabase.md).Flush

## Declaration

```csharp
public void Flush();
```

### Description

Triggers a manual update of the backing file.

When a change happens on the [PropertyDatabase](Search.PropertyDatabase.md), it is stored in memory until we update the backing file. If the [PropertyDatabase](Search.PropertyDatabase.md) is created with the flag **autoFlush** set to true, this is done automatically. If not, you have to trigger the update manually with [PropertyDatabase.Flush](Search.PropertyDatabase.Flush.md). This function is blocking until the operation completes.
