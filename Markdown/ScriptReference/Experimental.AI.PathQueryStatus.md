---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Experimental.AI.PathQueryStatus.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Experimental.AI.PathQueryStatus.html"
source_sha256: 06ca4ecefe9d3296d7f37f21df2122c073cca61106e8e853c565f7cb321a8b3a
---

**Method group is Obsolete**

# PathQueryStatus

enumeration

## Declaration

```csharp
Obsolete
```

### Description

Bit flags representing the resulting state of Experimental.AI.NavMeshQuery operations.

The main values are `Success`, `Failure` and `InProgress`. A status will usually have only one of these main flags set. The secondary flags (details) are set when specific issues have been encountered during the operation. `StatusDetailMask` is a bit mask that can be used to filter out these secondary flags.  
  
**Note:** Issues highlighted by the presence of certain detail flags in certain situations might refer to internal structures outside the control of users, thus they will not always be able to mitigate them by taking the necessary actions in their code. Ways for handling these situations will be made available in the future.
