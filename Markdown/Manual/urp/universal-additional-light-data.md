---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/urp/universal-additional-light-data.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/urp/universal-additional-light-data.html"
source_sha256: 9a3283daef236e456d700555ded93874f4b7173826a2c551bd60accbeb26d392
---

# Universal Additional Light Data component in URP

[Universal Additional Light Data](https://docs.unity3d.com/Packages/com.unity.render-pipelines.universal@latest/index.html?subfolder=/api/UnityEngine.Rendering.Universal.UniversalAdditionalLightData.html) is a component that the Universal Render Pipeline (URP) uses for internal data storage. The Universal Additional Light Data component allows URP to extend and override the functionality of Unity’s standard Light component.

In URP, a GameObject that has a Light component must also have a Universal Additional Light Data component. If your Project uses URP, Unity automatically adds the Universal Additional Light Data component when you create a Light GameObject. You cannot remove the Universal Additional Light Data component from a Light GameObject.
