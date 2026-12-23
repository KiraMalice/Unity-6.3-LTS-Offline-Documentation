---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.CallbackEventHandler.UnregisterAllRemovableCallbacks.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.CallbackEventHandler.UnregisterAllRemovableCallbacks.html"
source_sha256: fb945dcde8c959c384d2268f988f1082b3b8dc460b43fa1ba8183828fda11ea5
---

# [CallbackEventHandler](UIElements.CallbackEventHandler.md).UnregisterAllRemovableCallbacks

## Declaration

```csharp
public void UnregisterAllRemovableCallbacks();
```

### Description

Removes all callbacks registered with [CallbackOptions.Removable](UIElements.CallbackOptions.Removable.md) from the instance.

This method throws an InvalidOperationException if called while an event callback is in the
process of being invoked on this element.
