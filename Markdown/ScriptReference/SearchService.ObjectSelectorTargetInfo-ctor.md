---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/SearchService.ObjectSelectorTargetInfo-ctor.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/SearchService.ObjectSelectorTargetInfo-ctor.html"
source_sha256: 4ac8a46caf23dc31f4ec3f4cf07abd85ce8452339755b49b65b3c9c53a0a87dc
---

**Removed**

# ObjectSelectorTargetInfo Constructor

## Declaration

```csharp
Obsolete 


public ObjectSelectorTargetInfo(GlobalObjectId globalObjectId,
Object targetObject,
Type type);
```

### Parameters

| Parameter | Description |
| --- | --- |
| globalObjectId | The object's global identifier. |
| targetObject | The object's instance. It can be null if the object is not loaded. |
| type | The object's underlying type. It can be null if the object is not loaded. |

### Description

Creates an ObjectSelectorTargetInfo.

This structure is used to pass an object's information to an ObjectSelectorHandlerAttribute without loading the object if it is not needed.
