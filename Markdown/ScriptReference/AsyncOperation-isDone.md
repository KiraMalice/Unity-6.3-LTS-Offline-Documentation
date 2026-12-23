---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AsyncOperation-isDone.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AsyncOperation-isDone.html"
source_sha256: 948c2d9cc2798f33bb61d61c5d80b64669a038c2c83adebf2108dbca1feeb7c2
---

# [AsyncOperation](AsyncOperation.md).isDone

## Declaration

```csharp
public bool isDone;
```

### Description

When the value is true, then the operation has finished. Otherwise, the operation is in progress. (Read Only)

The value changing to true can be delayed if [AsyncOperation.allowSceneActivation](AsyncOperation-allowSceneActivation.md) is false. For more information, refer to [AsyncOperation.allowSceneActivation](AsyncOperation-allowSceneActivation.md).  
  
Additional resources: [progress](AsyncOperation-progress.md).
