---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlUpgradeService.GetUpgraderByName.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlUpgradeService.GetUpgraderByName.html"
source_sha256: b5090b498b6256508456ee575cdeb847b5ce3ede46d90007a1a730521117bf46
---

# [UxmlUpgradeService](UIElements.UxmlUpgradeService.md).GetUpgraderByName

## Declaration

```csharp
public UIElements.IUxmlUpgrader GetUpgraderByName(string name);
```

### Parameters

| Parameter | Description |
| --- | --- |
| name | The name of the upgrader to find. |

### Returns

**IUxmlUpgrader**
The upgrader with the specified name, or null if not found.

### Description

Get an upgrader by its name.
