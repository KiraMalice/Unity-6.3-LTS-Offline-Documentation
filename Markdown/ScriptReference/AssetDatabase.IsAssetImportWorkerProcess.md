---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/AssetDatabase.IsAssetImportWorkerProcess.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/AssetDatabase.IsAssetImportWorkerProcess.html"
source_sha256: 1c90e2f234ebe1d28a11a12f8f397cef29a8aaf1bf9613f605a2d1ba5592d097
---

# [AssetDatabase](AssetDatabase.md).IsAssetImportWorkerProcess

## Declaration

```csharp
public static bool IsAssetImportWorkerProcess();
```

### Returns

**bool**
`true` if running in an asset import worker process; `false` if running in the main Editor process.

### Description

Determines whether the current process is an Asset Import Worker process.

This method allows import code to detect whether it's running in the main Unity Editor process or in a separate asset import worker process. Asset import workers are long-running processes that communicate with the main Editor to import assets in parallel. Each worker maintains its own global state that persists between import jobs, and global state changes made in worker processes are not reflected in the main Editor process.  
  
Global state modifications during asset import can cause import results to vary between workers and over time, breaking deterministic asset processing and leading to unpredictable behavior. The best practice is to design import code to be stateless and self-contained using local variables, method parameters, or return values rather than static fields, global variables, or singleton patterns.  
  
Use this method only when you need to conditionally skip global state modifications that cannot be immediately refactored. For example, you might use it to avoid registering objects with singletons or writing to global caches when running in a worker process.
