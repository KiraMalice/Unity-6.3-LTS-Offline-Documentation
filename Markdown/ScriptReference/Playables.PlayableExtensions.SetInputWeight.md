---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableExtensions.SetInputWeight.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableExtensions.SetInputWeight.html"
source_sha256: b6d4483367a099304af8472afb1b30c303c492f21f620537a3e01ea7946779f4
---

# [PlayableExtensions](Playables.PlayableExtensions.md).SetInputWeight

## Declaration

```csharp
public static void SetInputWeight(U playable,
int inputIndex,
float weight);
```

## Declaration

```csharp
public static void SetInputWeight(U playable,
V input,
float weight);
```

### Parameters

| Parameter | Description |
| --- | --- |
| playable | The [Playable](Playables.Playable.md) used by this operation. |
| input | The connected [Playable](Playables.Playable.md) to change. |
| weight | The weight. Should be between 0 and 1. |

### Description

Changes the weight of the [Playable](Playables.Playable.md) connected to the current [Playable](Playables.Playable.md).

Use this templated extension method on any type that inherits from [IPlayable](Playables.IPlayable.md).
