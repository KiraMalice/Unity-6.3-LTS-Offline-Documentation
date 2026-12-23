---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlUpgradeService-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlUpgradeService-ctor.html"
source_sha256: 978882f4c48f1bcb85c95b62dbf949b04c40debccbdc6eaf4097456cd3820d09
---

# UxmlUpgradeService Constructor

## Declaration

```csharp
public UxmlUpgradeService();
```

### Description

Creates a new instance of the UxmlUpgradeService and initializes the list of upgraders by finding all types that implement the [IUxmlUpgrader](UIElements.IUxmlUpgrader.md) interface.
The upgraders are sorted by name for consistent execution order.
