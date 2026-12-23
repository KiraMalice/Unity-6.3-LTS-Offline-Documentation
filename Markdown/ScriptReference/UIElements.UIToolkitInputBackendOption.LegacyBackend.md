---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UIToolkitInputBackendOption.LegacyBackend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UIToolkitInputBackendOption.LegacyBackend.html"
source_sha256: 8c2441098c354a74ba5a6bf3e1e703025f2a1246f84fa6c18a93d0b44efb2310
---

**Method group is Obsolete**

# [UIToolkitInputBackendOption](UIElements.UIToolkitInputBackendOption.md).LegacyBackend

## Declaration

```csharp
Obsolete
```

### Description

The legacy backend relies on the Input Manager UnityEngine.Input class only and is not
compatible with the Input System package. This option will always try to use the old Input Manager.
If the Input Manager is not enabled as an active input handler, UI Toolkit runtime events will not work.
