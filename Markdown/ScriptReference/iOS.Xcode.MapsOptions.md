---
unity_version: "6000.3"
documentation_set: "ScriptReference"
source_html: "ScriptReference/iOS.Xcode.MapsOptions.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/ScriptReference/iOS.Xcode.MapsOptions.html"
source_sha256: 09986716b6f9e87d6da4741567faa01778e86155c57e14a615cf56e34ecdbb7a
---

# MapsOptions

enumeration

## Declaration

```csharp

```

### Description

Describes various navigational options that your application can use to receive route data from the Maps app. The values are flags that you can combine using the bitwise OR (`|`) operator.

Use this enum with [ProjectCapabilityManager.AddMaps](iOS.Xcode.ProjectCapabilityManager.AddMaps.md) when adding the Maps capability to an Xcode project. Pass one or more combined flags to declare the routing modes your app supports (for example, car, transit, pedestrian). This configures the project's `Info.plist` and capabilities so the app can receive directions from the Maps app for the selected modes.

### Properties

| Property | Description |
| --- | --- |
| [None](iOS.Xcode.MapsOptions.None.md) | No Maps routing information is necessary. |
| [Airplane](iOS.Xcode.MapsOptions.Airplane.md) | Provide routing information for airplane travel. |
| [Bike](iOS.Xcode.MapsOptions.Bike.md) | Provide routing information for bicycle travel. |
| [Bus](iOS.Xcode.MapsOptions.Bus.md) | Provide routing information for bus travel. |
| [Car](iOS.Xcode.MapsOptions.Car.md) | Provide routing information for car travel. |
| [Ferry](iOS.Xcode.MapsOptions.Ferry.md) | Provide routing information for ferry travel. |
| [Pedestrian](iOS.Xcode.MapsOptions.Pedestrian.md) | Provide routing information for pedestrian travel. |
| [RideSharing](iOS.Xcode.MapsOptions.RideSharing.md) | Provide routing information for ride sharing travel. |
| [StreetCar](iOS.Xcode.MapsOptions.StreetCar.md) | Provide routing information for street car travel. |
| [Subway](iOS.Xcode.MapsOptions.Subway.md) | Provide routing information for subway travel. |
| [Taxi](iOS.Xcode.MapsOptions.Taxi.md) | Provide routing information for taxi travel. |
| [Train](iOS.Xcode.MapsOptions.Train.md) | Provide routing information for train travel. |
| [Other](iOS.Xcode.MapsOptions.Other.md) | Provide routing information for other types of travel. |
