---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlUpgradeService.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlUpgradeService.html"
source_sha256: b4a9a1c0358d45edaca0d857861947bd288897b311da730384e45dae0e6e7a46
---

# UxmlUpgradeService

class in
UnityEditor.UIElements

## Declaration

```csharp

```

### Description

Service for applying UXML upgrades to [VisualTreeAsset](UIElements.VisualTreeAsset.md).

### Properties

| Property | Description |
| --- | --- |
| [upgraders](UIElements.UxmlUpgradeService-upgraders.md) | Get the list of all registered upgraders. |

### Constructors

| Constructor | Description |
| --- | --- |
| [UxmlUpgradeService](UIElements.UxmlUpgradeService-ctor.md) | Creates a new instance of the UxmlUpgradeService and initializes the list of upgraders by finding all types that implement the IUxmlUpgrader interface. The upgraders are sorted by name for consistent execution order. |

### Public Methods

| Method | Description |
| --- | --- |
| [ApplyUpgrades](UIElements.UxmlUpgradeService.ApplyUpgrades.md) | Apply all enabled upgrades to the specified assets. |
| [GetUpgraderByName](UIElements.UxmlUpgradeService.GetUpgraderByName.md) | Get an upgrader by its name. |
| [IsUpgraderEnabled](UIElements.UxmlUpgradeService.IsUpgraderEnabled.md) | Check if an upgrader is enabled. |
| [SetUpgraderEnabled](UIElements.UxmlUpgradeService.SetUpgraderEnabled.md) | Enable or disable a specific upgrader. |
