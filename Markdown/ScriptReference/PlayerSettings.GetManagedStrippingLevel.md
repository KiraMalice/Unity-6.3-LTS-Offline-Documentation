---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PlayerSettings.GetManagedStrippingLevel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PlayerSettings.GetManagedStrippingLevel.html"
source_sha256: a9e075ee1bbc8803bbf7f4248d8c585c377724152b6259d7e55de6b31413a799
---

# [PlayerSettings](PlayerSettings.md).GetManagedStrippingLevel

[Switch to Manual](../Manual/class-PlayerSettings.md "Go to PlayerSettings Component in the Manual")

## Declaration

```csharp
public static ManagedStrippingLevel GetManagedStrippingLevel(Build.NamedBuildTarget buildTarget);
```

### Parameters

| Parameter | Description |
| --- | --- |
| buildTarget | The [NamedBuildTarget](Build.NamedBuildTarget.md). |

### Returns

**ManagedStrippingLevel**
Returns the default [ManagedStrippingLevel](ManagedStrippingLevel.md) for the build target you select.

### Description

Gets the managed code stripping level set for the build target you select

---

## Declaration

```csharp
Obsolete 


public static ManagedStrippingLevel GetManagedStrippingLevel(BuildTargetGroup targetGroup);
```

### Parameters

| Parameter | Description |
| --- | --- |
| targetGroup | The target platform group whose code stripping level you want to retrieve. |

### Description

BuildTargetGroup is marked for deprecation in the future. Use [NamedBuildTarget](Build.NamedBuildTarget.md) instead.
