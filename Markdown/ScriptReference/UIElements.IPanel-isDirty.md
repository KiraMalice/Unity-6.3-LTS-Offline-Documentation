---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.IPanel-isDirty.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.IPanel-isDirty.html"
source_sha256: f0a425b54d77f115e5b773e578009a7a83918ede0cd08a7abd381568f10f0ec9
---

# [IPanel](UIElements.IPanel.md).isDirty

## Declaration

```csharp
public bool isDirty;
```

### Description

Checks whether any element within the panel has had any changes to its state since the panel was last rendered.

This method doesn't verify if any bindings have been updated, if there are any pending transitions, or if any referenced assets (such as renderTexture, panelSettings, or textSettings) have been modified.
