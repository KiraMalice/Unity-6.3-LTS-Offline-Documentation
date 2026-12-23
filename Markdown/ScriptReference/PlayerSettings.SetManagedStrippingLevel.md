---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.SetManagedStrippingLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.SetManagedStrippingLevel.html"
source_sha256: 5dad18f997ece6d5401e2818f8e7f9bae231e23ce9ac76df293cd33af0cbad74
---

# [PlayerSettings](PlayerSettings.md).SetManagedStrippingLevel

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static void SetManagedStrippingLevel(Build.NamedBuildTarget buildTarget,
ManagedStrippingLevel level);
```

## Declaration

```csharp
Obsolete 


public static void SetManagedStrippingLevel(BuildTargetGroup targetGroup,
ManagedStrippingLevel level);
```

### Parameters

| Parameter | Description |
| --- | --- |
| level | The desired managed code stripping level. |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Description

Sets the managed code stripping level for specified build target.

During the build process, Unity strips unused code from your project's managed and dynamically linked libraries. Stripping code results in a much smaller executable but can remove code you'd like to use.  
  
 The [ManagedStrippingLevel](ManagedStrippingLevel.md) Enum defines the options you can use to specify the rate at which Unity should remove unused code or to disable code stripping altogether.  
  
 Additional resources: [GetManagedStrippingLevel](PlayerSettings.GetManagedStrippingLevel.md), [Managed code stripping](../Manual/ManagedCodeStripping.md).  
  
 BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
