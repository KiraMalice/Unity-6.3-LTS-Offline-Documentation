---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.GetParentId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.GetParentId.html"
source_sha256: 49c6952d70dd95915f91cf094953824dfe7026802e9ec34d7e3055e96546fdca
---

# [Progress](Progress.md).GetParentId

## Declaration

```csharp
public static int GetParentId(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**int**
The unique ID of the progress indicator's parent. If the progress indicator is not a child of any other progress indicators, returns -1.

### Description

Gets the unique ID of the progress indicator's parent, if any.
