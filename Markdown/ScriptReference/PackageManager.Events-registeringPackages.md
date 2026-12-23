---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PackageManager.Events-registeringPackages.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PackageManager.Events-registeringPackages.html"
source_sha256: cc46b56555382118dcdc4deec20ca2f157d956f81291a1f8b0f20c429c3cab4a
---

# [Events](PackageManager.Events.md).registeringPackages

[Switch to Manual](../Manual/class-PackageManager.md "Go to PackageManager Component in the Manual")

## Declaration

```csharp

```

### Parameters

| Parameter | Description |
| --- | --- |
| value | A [PackageRegistrationEventArgs](PackageManager.PackageRegistrationEventArgs.md) structure describing the modifications to the registered packages list. |

### Description

Event raised before applying changes to the registered packages list.

Occurs before the asset database begins refreshing. Packages about to be modified or removed are still present and functional, because the package registration process has not yet begun.   
 **Note:** There is no guarantee that the [AssetPostprocessor](AssetPostprocessor.md) pipeline will finish by the time this event is raised, so don't rely on the execution order for pre-processing events.
