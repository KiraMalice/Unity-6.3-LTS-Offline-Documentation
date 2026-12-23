---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Progress.GetUpdateDateTime.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Progress.GetUpdateDateTime.html"
source_sha256: 0f1910da5feed4bb871c9dd61bf4199a1ace7034544eadc24361b61c929b3b6e
---

# [Progress](Progress.md).GetUpdateDateTime

## Declaration

```csharp
public static long GetUpdateDateTime(int id);
```

### Parameters

| Parameter | Description |
| --- | --- |
| id | The progress indicator's unique ID. |

### Returns

**long**
The timestamp of the progress indicator's last update.

### Description

Gets the time that the progress indicator last changed, or finished.
