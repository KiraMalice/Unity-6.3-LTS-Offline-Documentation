---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/PhysicsJobOptions2D-islandSolverCostThreshold.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/PhysicsJobOptions2D-islandSolverCostThreshold.html"
source_sha256: bb225edfaa5818137ace0ffc1ac4fdb5ea9c9123321e143dc4f445a75512699b
---

# [PhysicsJobOptions2D](PhysicsJobOptions2D.md).islandSolverCostThreshold

## Declaration

```csharp
public int islandSolverCostThreshold;
```

### Description

The minimum threshold cost of all bodies, contacts and joints in an island during discrete island solving.

The discrete island solver generates "islands", which are bodies connected together by contacts. These contact islands are solved together as they all potentially affect each other when moving. The first stage is generating the contact islands. When a contact island has been created, it can then be evaluated in a job. However, executing lots of small contact islands each as a job can lead to lots of jobs, and can be very inefficient. To reduce the number of contact islands processed by each job, each job island has a cost associated with it. A job island's cost is automatically calculated by summing the cost of the island's bodies, contacts and joints. Each of these has its own scaling property, [islandSolverBodyCostScale](PhysicsJobOptions2D-islandSolverBodyCostScale.md), [islandSolverContactCostScale](PhysicsJobOptions2D-islandSolverContactCostScale.md) and [islandSolverJointCostScale](PhysicsJobOptions2D-islandSolverJointCostScale.md) respectively. The island is only processed by a job if the total cost of the island is above the [islandSolverCostThreshold](PhysicsJobOptions2D-islandSolverCostThreshold.md).  
  
Increasing the cost threshold will increase the number of islands solved in each job. Depending on the number and size of contact islands, this allows you to control the efficiency of discrete island solving.
