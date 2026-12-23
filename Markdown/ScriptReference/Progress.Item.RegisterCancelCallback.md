---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.RegisterCancelCallback.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.RegisterCancelCallback.html"
source_sha256: 721f9ebce4d9278fb4c90cf7ef157676cbb16ded298e375ebfefd55b963e8f88
---

# [Progress.Item](Progress.Item.md).RegisterCancelCallback

## Declaration

```csharp
public void RegisterCancelCallback(Func<bool> callback);
```

### Parameters

| Parameter | Description |
| --- | --- |
| callback | The function called when a progress indicator's associated task is canceled. |

### Description

Registers a callback that is called when the user cancels a running progress indicator's associated task.

Additional resources: [Progress.RegisterCancelCallback](Progress.RegisterCancelCallback.md), [Progress.Item.UnregisterCancelCallback](Progress.Item.UnregisterCancelCallback.md), [Progress.Item.Cancel](Progress.Item.Cancel.md).
