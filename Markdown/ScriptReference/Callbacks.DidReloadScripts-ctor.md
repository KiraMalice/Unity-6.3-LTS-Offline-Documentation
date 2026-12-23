---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Callbacks.DidReloadScripts-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Callbacks.DidReloadScripts-ctor.html"
source_sha256: 70fd5fb7b8590041365232cde99e9fe1fb12c1f058fd6564a2ed19b02bc6c54b
---

# DidReloadScripts Constructor

## Declaration

```csharp
public DidReloadScripts();
```

## Declaration

```csharp
public DidReloadScripts(int callbackOrder);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callbackOrder | Order in which separate attributes will be processed. |

### Description

DidReloadScripts attribute.

The `callbackOrder` parameter determines the order in which the DidReloadScripts notifications will occur. Lower numbers will report earlier than higher numbers and Unity's internal processing has an order value of zero.
