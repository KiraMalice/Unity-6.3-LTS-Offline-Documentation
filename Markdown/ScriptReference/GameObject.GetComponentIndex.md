---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/GameObject.GetComponentIndex.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/GameObject.GetComponentIndex.html"
source_sha256: 619b8de19ba8208166d73c29e1609af2455bc34b21cb0ce369b1453d8afb34ce
---

# [GameObject](GameObject.md).GetComponentIndex

[Switch to Manual](../Manual/class-GameObject.md "Go to GameObject Component in the Manual")

## Declaration

```csharp
public int GetComponentIndex(Component component);
```

### Parameters

| Parameter | Description |
| --- | --- |
| component | The component to search for. |

### Returns

**int**
The index of the specified Component if it exists. Otherwise, returns `-1`.

### Description

Retrieves the index of the specified component in the array of components attached to the GameObject.
