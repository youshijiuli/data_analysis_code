# matplotlib_bugs

TypeError: FigureBase.gca() got an unexpected keyword argument 'projection

解决方案：

```
ax = fig.gca(projection='3d')                                #原来的代码
ax = fig.add_axes(Axes3D(fig))                            #改正后的代码
```

