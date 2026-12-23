---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/WheelCollider.ConfigureVehicleSubsteps.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/WheelCollider.ConfigureVehicleSubsteps.html"
source_sha256: 4e88b0e5874081eab60ea6fa984bece752c198f9b4c360698c6baf5d01670295
---

# [WheelCollider](WheelCollider.md).ConfigureVehicleSubsteps

[Switch to Manual](../Manual/class-WheelCollider.md "Go to WheelCollider Component in the Manual")

## Declaration

```csharp
public void ConfigureVehicleSubsteps(float speedThreshold,
int stepsBelowThreshold,
int stepsAboveThreshold);
```

### Parameters

| Parameter | Description |
| --- | --- |
| speedThreshold | The speed threshold of the sub-stepping algorithm. |
| stepsBelowThreshold | Amount of simulation sub-steps when vehicle's speed is below speedThreshold. |
| stepsAboveThreshold | Amount of simulation sub-steps when vehicle's speed is above speedThreshold. |

### Description

Configure vehicle sub-stepping parameters.

Every time a fixed update happens, the vehicle simulation splits this fixed delta time into smaller sub-steps and calculates suspension and tire forces per each smaller delta. Then, it would sum up all resulting forces and torques, integrate them, and apply to the vehicle's body.  
  
Using this function you can customize how many sub-steps will be performed by the simulation above and below the speed threshold.  
  
It's enough to call this function only once per each vehicle, as it actually sets parameters to the vehicle but not to a wheel.
