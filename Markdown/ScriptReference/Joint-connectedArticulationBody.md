---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Joint-connectedArticulationBody.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Joint-connectedArticulationBody.html"
source_sha256: b4570b5cc9366bf7e24f30275b79d8f9322cc3ac7e3de102d9b5b569b3e139e1
---

# [Joint](Joint.md).connectedArticulationBody

## Declaration

```csharp
public ArticulationBody connectedArticulationBody;
```

### Description

A reference to an articulation body this joint connects to.

A joint can connect to only one of [Joint.connectedBody](Joint-connectedBody.md) and [Joint.connectedArticulationBody](Joint-connectedArticulationBody.md). If both are set, [Joint.connectedBody](Joint-connectedBody.md) takes precedence.
