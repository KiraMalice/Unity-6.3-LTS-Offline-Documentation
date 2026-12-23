---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.Item.Cancel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.Item.Cancel.html"
source_sha256: fe64146ecde1860195997aeb0b2d851c13144adb1b04ff6a3fe36840ef82274e
---

# [Progress.Item](Progress.Item.md).Cancel

## Declaration

```csharp
public bool Cancel();
```

### Returns

**bool**
True if the associated task is cancelled, false if something prevents it from being cancelled.

### Description

Cancels a running progress indicator.

Additional resources: [Progress.Cancel](Progress.Cancel.md), [Progress.Item.RegisterCancelCallback](Progress.Item.RegisterCancelCallback.md), [Progress.Item.UnregisterCancelCallback](Progress.Item.UnregisterCancelCallback.md).
