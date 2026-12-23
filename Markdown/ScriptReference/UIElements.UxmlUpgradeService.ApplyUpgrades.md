---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/UIElements.UxmlUpgradeService.ApplyUpgrades.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/UIElements.UxmlUpgradeService.ApplyUpgrades.html"
source_sha256: 1913ddfcb0fc602e38e74398a6d31d379ccd5b35b6f61cd5d7e50b12a601ef63
---

# [UxmlUpgradeService](UIElements.UxmlUpgradeService.md).ApplyUpgrades

## Declaration

```csharp
public void ApplyUpgrades(List<VisualTreeAsset> assets);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | The assets to upgrade. |

### Description

Apply all enabled upgrades to the specified assets.

---

## Declaration

```csharp
public void ApplyUpgrades(List<VisualTreeAsset> assets,
List<IUxmlUpgrader> upgradersToRun);
```

### Parameters

| Parameter | Description |
| --- | --- |
| assets | The assets to upgrade. |
| upgradersToRun | List of specific upgraders to run. |

### Description

Apply specific upgrades to the specified assets.
