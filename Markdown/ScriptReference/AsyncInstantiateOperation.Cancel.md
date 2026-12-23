---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AsyncInstantiateOperation.Cancel.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AsyncInstantiateOperation.Cancel.html"
source_sha256: d32c47f13403c654b6810105645e8efcab018d5c4625077d7d3329bea18ea3c6
---

# [AsyncInstantiateOperation](AsyncInstantiateOperation.md).Cancel

## Declaration

```csharp
public void Cancel();
```

### Description

Method that cancels all the operations connected to the asynchronous instantiation if the operation is not done yet, that is, where isDone == false. This method deletes all the objects created so far, which are not visible to users while they're not activated, and stops all the internal jobs connected to the operation.

Cancellation is asynchronous, meaning some jobs can still be done after this call. However, Unity won't instantiate anything new for those jobs after this method runs.
If the operation completes successfully, calling this method won't have any effect.
