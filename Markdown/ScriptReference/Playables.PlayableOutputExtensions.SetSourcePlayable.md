---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Playables.PlayableOutputExtensions.SetSourcePlayable.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Playables.PlayableOutputExtensions.SetSourcePlayable.html"
source_sha256: dcd20ab2360827761eaac0fe7be8bbffb995bd65baa6fc854e3efc34e0c10c24
---

# [PlayableOutputExtensions](Playables.PlayableOutputExtensions.md).SetSourcePlayable

## Declaration

```csharp
public static void SetSourcePlayable(U output,
V value,
int port);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The [PlayableOutput](Playables.PlayableOutput.md) used by this operation. |
| value | The new source Playable. |
| port | The new output port value. |

### Description

Sets which playable that computes the output and which sub-tree index.

---

## Declaration

```csharp
public static void SetSourcePlayable(U output,
V value);
```

### Parameters

| Parameter | Description |
| --- | --- |
| output | The [PlayableOutput](Playables.PlayableOutput.md) used by this operation. |
| value | The new source Playable. |

### Description

Sets which playable that computes the output.
