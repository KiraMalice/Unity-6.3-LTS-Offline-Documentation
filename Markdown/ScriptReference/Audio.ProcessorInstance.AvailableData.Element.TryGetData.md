---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Audio.ProcessorInstance.AvailableData.Element.TryGetData.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Audio.ProcessorInstance.AvailableData.Element.TryGetData.html"
source_sha256: 85280c5c381bdfcaf2932367f789f7f7130069e19e8e6b67d1cc12caf013922f
---

**Removed**

# [ProcessorInstance.AvailableData.Element](Audio.ProcessorInstance.AvailableData.Element.md).TryGetData

## Declaration

```csharp
Obsolete 


public bool TryGetData(out T data);
```

### Parameters

| Parameter | Description |
| --- | --- |
| data | The typed piece of data to be extracted. |

### Returns

**bool**
Whether this ProcessorInstance.AvailableData.Element is of the same type as `T`, and if so,
whether the parameter was updated.

### Description

Test and return a piece of typed data if this ProcessorInstance.AvailableData.Element matches the type given.

Additional resources: ProcessorInstance.AvailableData
