---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ObjectChangeEventStream.GetEventType.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ObjectChangeEventStream.GetEventType.html"
source_sha256: b0e0bbec1cd0f9b8e207d53627163fbb7d914aa3e6871aa72d922fe5d8d5c797
---

# [ObjectChangeEventStream](ObjectChangeEventStream.md).GetEventType

## Declaration

```csharp
public ObjectChangeKind GetEventType(int eventIdx);
```

### Parameters

| Parameter | Description |
| --- | --- |
| eventIdx | The index of the event whose type should be returned. |

### Returns

**ObjectChangeKind**
The type of the event at the specified index.

### Description

Returns the type of the event at the specified index.

Use this function to query the type of an event before using any of the other functions (e.g. ObjectChangeEventStream.GetChangeAssetObjectEvent) to retrieve the event data.
