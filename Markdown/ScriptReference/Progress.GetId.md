---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.GetId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.GetId.html"
source_sha256: 13dd62dec5894ad811a25bbd20a3d741a6d43147432faf3f0ccdd2864125738c
---

# [Progress](Progress.md).GetId

## Declaration

```csharp
public static int GetId(int index);
```

### Parameters

| Parameter | Description |
| --- | --- |
| index | The valid index for a progress indicator. |

### Returns

**int**
The progress indicator's unique ID, or -1 if the unique ID is not available.

### Description

Finds a progress indicator's unique ID using its index in the set of all available progress indicators.
