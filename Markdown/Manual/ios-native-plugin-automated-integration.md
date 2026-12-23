---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/ios-native-plugin-automated-integration.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/ios-native-plugin-automated-integration.html"
source_sha256: fde1428b5d723427e2f3c821f36cd4c4a2fad3ac13c7264db51c9d41956166ca
---

# Automated plug-in integration

Unity supports automated plug-in integration and copies files with the following extensions to the generated Xcode project: `.a`, `.m` , `.mm`, `.c`, `.cpp`, `.h`, `.swift`.

To enable automated plug-in integration, enable iOS plug-ins in the Plug-in Inspector.

If you place files with these extensions in the `Assets/Plugins/iOS` folder, Unity only enables them for the iOS platform.

**Note:** Files copied to the generated Xcode project are no longer linked to their counterparts in your Unity Project. If you change these files in Xcode, you must copy them back into your Unity Project. Otherwise, Unity will overwrite them the next time you build your Project.

## Additional resources

- [Unity native plug-in example for iOS](ios-native-plugin-bonjour-sample.md)
