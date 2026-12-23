---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Rendering.ObjectIdResult.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Rendering.ObjectIdResult.html"
source_sha256: b656a0ee26162f02ae742b7f4b01784704a879b71d9fc93a54ad50bfb1144fe7
---

# ObjectIdResult

class in
UnityEngine.Rendering

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

The results of an ObjectIdRequest, stored in ObjectIdRequest.\_result, containing the [ObjectIdResult.idToObjectMapping](Rendering.ObjectIdResult-idToObjectMapping.md) that is needed to interpret the color-encoded object IDs that are rendered in the ObjectIdRequest.\_destination RenderTexture.

Please see [ObjectIdRequest](Rendering.ObjectIdRequest.md) for further information and examples on submitting and using the results of this request.  
  
Additional resources: [ObjectIdRequest](Rendering.ObjectIdRequest.md).

### Properties

| Property | Description |
| --- | --- |
| [idToObjectMapping](Rendering.ObjectIdResult-idToObjectMapping.md) | An array of Objects that can be used to deterimine the object at each pixel in ObjectIdRequest.\_destination, first by decoding colors from ObjectIdRequest.\_destination to an index using ObjectIdResult.DecodeIdFromColor, and then by looking up this index in this array. |

### Static Methods

| Method | Description |
| --- | --- |
| [DecodeIdFromColor](Rendering.ObjectIdResult.DecodeIdFromColor.md) | A utility function that can be used to decode colors from ObjectIdRequest.\_destination to an index that can then be looked up in ObjectIdResult.\_idToObjectMapping. |
