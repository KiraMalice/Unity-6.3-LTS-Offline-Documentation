---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/windowsstore-deployment.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/windowsstore-deployment.html"
source_sha256: 29b99d1dee5f0ec200ac2943a1ba53df74ee681cacf36b0a2d73aab24626c6ad
---

# Deploy a UWP application

To deploy your Universal Windows Platform (UWP) application, you first need to [build your project](windowsstore-buildsettings.md). After Unity generates your Visual Studio solution, you can deploy your application. For more information, refer to Microsoft documentation on [deploying UWP apps from Visual Studio](https://learn.microsoft.com/en-us/visualstudio/debugger/deploy-windows-store-apps-from-visual-studio).

Use the following steps to deploy your UWP application:

1. On the Visual Studio debugger toolbar, choose the deployment target from the dropdown list next to the **Start Debugging** button.  
   If you are deploying to a remote device, refer to [Microsoft documentation on how to specify a remote device](https://learn.microsoft.com/en-us/visualstudio/debugger/deploy-windows-store-apps-from-visual-studio).
2. On the **Build** menu, choose **Deploy**.

## Additional resources

- [Deploy a UWP app with the Windows Device Portal](windowsstore-deviceportal.md)
