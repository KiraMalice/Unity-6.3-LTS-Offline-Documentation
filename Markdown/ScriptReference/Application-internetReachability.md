---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/Application-internetReachability.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/Application-internetReachability.html"
source_sha256: e541de1ac56f1b2a1ef3f7058747f61e36d99f5c7e2f6162ff61fa973399eabb
---

# [Application](Application.md).internetReachability

## Declaration

```csharp
public static NetworkReachability internetReachability;
```

### Description

Returns the type of internet reachability currently possible on the device.

This property is mostly useful on handhelds to distinguish fast and
cheap WiFi connection from carrier networking.  
  
**Note**: Do not use this property to determine the actual connectivity. For example, the device can be connected to a hot spot, but not have the actual route to the network.   
  
Non-handhelds are considered to be always capable of [NetworkReachability.ReachableViaLocalAreaNetwork](NetworkReachability.ReachableViaLocalAreaNetwork.md).
