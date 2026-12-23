---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/ArticulationBody.GetDofStartIndices.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/ArticulationBody.GetDofStartIndices.html"
source_sha256: c3db3d2d311eaeba9a0765929a017a7b1733fd1176351f3f07cbf76f83a478bc
---

# [ArticulationBody](ArticulationBody.md).GetDofStartIndices

[Switch to Manual](../Manual/class-ArticulationBody.md "Go to ArticulationBody Component in the Manual")

## Declaration

```csharp
public int GetDofStartIndices(List<int> dofStartIndices);
```

### Parameters

| Parameter | Description |
| --- | --- |
| dofStartIndices | Supplied list of integers to read back and store the data. |

### Returns

**int**
Total degrees of freedom for the entire hierarchy of articulation bodies.

### Description

Calculates and reads back reduced coordinate data start indexes in reduced coordinate data buffer for every articulation body in the hierarchy.

In order to read back or set entire articulation hierarchy data in reduced coordinates where every degree of freedom is represented by float value, one needs to find the location of reduced cordinates data for particular ArticulationBody.
This can be achieved by calling [ArticulationBody.GetDofStartIndices](ArticulationBody.GetDofStartIndices.md) and indexing resulting list by the particular body index via [ArticulationBody.index](ArticulationBody-index.md).
Number of degrees of freedom for particular articulation body can be found using [ArticulationBody.dofCount](ArticulationBody-dofCount.md).
Additional resources: [index](ArticulationBody-index.md), [GetDofStartIndices](ArticulationBody.GetDofStartIndices.md), [dofCount](ArticulationBody-dofCount.md).
