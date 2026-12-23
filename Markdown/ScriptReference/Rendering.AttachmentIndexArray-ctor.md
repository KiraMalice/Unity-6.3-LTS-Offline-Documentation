---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.AttachmentIndexArray-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.AttachmentIndexArray-ctor.html"
source_sha256: 1eb5e75e61b8bba8b1d3f5a3db5bb2480abc2f480f5fcb394bb7a8c0851744fa
---

# AttachmentIndexArray Constructor

## Declaration

```csharp
public AttachmentIndexArray(int numAttachments);
```

## Declaration

```csharp
public AttachmentIndexArray(int[] attachments);
```

## Declaration

```csharp
public AttachmentIndexArray(NativeArray<int> attachments);
```

### Parameters

| Parameter | Description |
| --- | --- |
| numAttachments | Number of indices to allocate. |
| attachments | Allocate and copy the passed-in list of indices. |

### Description

Create and initialize a new AttachmentIndexArray.

Individual items can be read/writen using the indexer operator.
