---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/HandleUtility.DecodeSelectionId.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/HandleUtility.DecodeSelectionId.html"
source_sha256: fe60659540c3e143172f02f00709188279d6612cfedbb1cf3521e882efe801e7
---

# [HandleUtility](HandleUtility.md).DecodeSelectionId

## Declaration

```csharp
public static int DecodeSelectionId(Vector4 selectionId);
```

### Parameters

| Parameter | Description |
| --- | --- |
| selectionId | The selection ID retrieved from GPU to translate into a picking index. |

### Returns

**int**
The decoded picking index.

### Description

Translates a Vector4 `selectionId` value retrieved from GPU into a single integer picking index.

Additional resources: [HandleUtility.EncodeSelectionId](HandleUtility.EncodeSelectionId.md).
