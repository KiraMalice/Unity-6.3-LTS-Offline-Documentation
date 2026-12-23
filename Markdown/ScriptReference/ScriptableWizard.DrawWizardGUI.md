---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ScriptableWizard.DrawWizardGUI.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ScriptableWizard.DrawWizardGUI.html"
source_sha256: 9edbeb1cc6a6c38d140a509db53b35c2bab1b2ec81b0da35d0bc133ce996ae56
---

# [ScriptableWizard](ScriptableWizard.md).DrawWizardGUI

## Declaration

```csharp
protected bool DrawWizardGUI();
```

### Returns

**bool**
Returns true if any property has been modified.

### Description

Will be called for drawing contents when the ScriptableWizard needs to update its GUI.

Derived class may override this function to provide customized behaviour for GUI drawing. The default behaviour is to draw property fields for all public properties on the wizard, arranged vertically.
