---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerIsReadOnlyAttribute.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Unity.Collections.LowLevel.Unsafe.NativeContainerIsReadOnlyAttribute.html"
source_sha256: 30224309c71c4f8226f858cb7c4712d946a4c254045665313e2cb24f57a43312
---

# NativeContainerIsReadOnlyAttribute

class in
Unity.Collections.LowLevel.Unsafe

/

Implemented in:[UnityEngine.CoreModule](UnityEngine.CoreModule.md)

## Declaration

```csharp

```

### Description

Marks a native container type as read only.

Use this attribute when defining a read-only interface to the data stored in a native container.  
  
Providing a read-only interface to a native collection can help to use your container efficiently because it removes any ambiguity about whether the code is reading or
writing the data when scheduling a job.   
  
Native container types marked with this attribute must only allow read access. Applying this attribute doesn't prevent code that uses the native container type from
attempting to write to the native container.  
  
For information on creating your own native container, refer to the User Manual documentation on [Implement a custom native container](../Manual/job-system-custom-nativecontainer.md).
