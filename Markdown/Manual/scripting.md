---
unity_version: "6000.3"
documentation_set: "Manual"
source_html: "Manual/scripting.html"
source_url: "https://docs.unity3d.com/6000.3/Documentation/Manual/scripting.html"
source_sha256: 8cf932ccefa02c10ce7b5bfec7234b56ad02a20099594d2b663c282243cf266c
---

# Gameplay programming

Programming in Unity refers to authoring your project’s functionality in code rather than through the Unity Editor UI. This allows you to go beyond what can be done in the Editor UI alone. Interacting directly with the public Unity APIs allows for finer control and a greater degree of customization.

Learning to program in particular languages is beyond the scope of this section. However, there are many books, tutorials, and other resources for learning how to program with Unity. Refer to [Unity Learn](http://unity3d.com/learn) for further details.

| **Topic** | **Description** |
| --- | --- |
| **[Get started with programming in Unity](scripting-get-started.md)** | Get started with creating, naming, and editing your first Unity scripts. |
| **[Programming with math](programming-math.md)** | Use Unity’s mathematical APIs to apply trigonometric, logarithmic, and other functions in your application, move objects with vectors, and generate random values. |
| **[Control when your code updates](managing-update-order.md)** | Understand the order in which Unity executes your script components and the lifecycle callbacks within those scripts during the runtime application loop. |
| **[Manage time and frame rate](managing-time-and-frame-rate.md)** | Understand how Unity measures time so you can manage the rate at which time passes in your application and ensure values update according to the appropriate time scale. |
| **[Distribute work across threads](programming-distribute-work-threads.md)** | Move work off the main thread so that expensive operations don’t block frame updates. |
| **[Split tasks across frames with coroutines](coroutines-section.md)** | Split the execution of a task synchronously across multiple scenes with coroutines. This can be useful for tasks that should progress gradually over several frames, such as a fade out effect. |
| **[Handle type data generically with Unity Properties](properties.md)** | Use the Unity Properties API to generically discover and manipulate object properties at runtime. |
| **[Interacting with web servers](web-request.md)** | Use the UnityWebRequest system to allow your application to interact with a web server via HTTP. |

## Additional resources and examples

- 📖 **E-Book**: [Use a C# style guide for clean and scalable game code (Unity 6 edition)](https://unity.com/resources/c-sharp-style-guide-unity-6?isGated=false)
- 📖 **E-Book**: [Level up your code with design patterns and SOLID](https://unity.com/resources/design-patterns-solid-ebook?isGated=false)
- 📖 **E-Book**: [Create modular game architecture in Unity with ScriptableObjects](https://unity.com/resources/create-modular-game-architecture-with-scriptable-objects-ebook?isGated=false)
- 📖 **E-Book**: [Introduction to the Data-Oriented Technology Stack for advanced Unity developers](https://unity.com/resources/introduction-to-dots-ebook?isGated=false)
- 💡 **Resources**: [Unity Learn Scripting tutorials](https://learn.unity.com/search?topics=Scripting)
- 💡 **Resources**: [An example of a Unity C# code style guide](https://github.com/thomasjacobsen-unity/Unity-Code-Style-Guide)
- ⚙️ **Sample project**: [Level up your code with design patterns and SOLID](https://assetstore.unity.com/packages/essentials/tutorial-projects/level-up-your-code-with-design-patterns-and-solid-289616)
- ⚙️ **Sample project**: [ScriptableObjects Paddle Ball project](https://github.com/UnityTechnologies/PaddleGameSO)
- 📺 **Video**: [Tips for creating your own C# code style guide](https://youtu.be/bKGMkkf4X0o)
- 📺 **Video**: [Level up your code with game programming patterns: Command pattern](https://youtu.be/attURV3JWKQ)
- 📺 **Video**: [Level up your code with game programming patterns: Factory pattern](https://youtu.be/lJMY0YdaY9c)
- 📺 **Video**: [Level up your code with game programming patterns: Model-view-presenter](https://youtu.be/agoe5BdLzdk)
- 📺 **Video**: [Level up your code with game programming design patterns: Object pool](https://youtu.be/U08ScgT3RVM)
- 📺 **Video**: [Level up your code with game programming patterns: Pattern combo](https://youtu.be/3xvsaGMb-M0)
- 👥 **Community**: [Scripting section at Unity Discussions](https://discussions.unity.com/lists/scripting)
