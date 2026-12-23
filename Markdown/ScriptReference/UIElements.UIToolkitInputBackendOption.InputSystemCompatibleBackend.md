---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UIToolkitInputBackendOption.InputSystemCompatibleBackend.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UIToolkitInputBackendOption.InputSystemCompatibleBackend.html"
source_sha256: ccf9e2c4d80f5398a9b0c35fea2ca9fe9300bd5c86890a9790f74fa4d7890612
---

**Method group is Obsolete**

# [UIToolkitInputBackendOption](UIElements.UIToolkitInputBackendOption.md).InputSystemCompatibleBackend

## Declaration

```csharp
Obsolete
```

### Description

The new Input System compatible backend allows the Input System package to send its input to UI Toolkit
directly, removing the need for an UnityEngine.EventSystems.EventSystem in the user scene.
This option will use the Input System package is available, and the old Input Manager if not.
