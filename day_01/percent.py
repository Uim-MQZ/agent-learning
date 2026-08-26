import time

for i in range(101):
    #实现加载进度条的效果
    bar = '[' + '=' *(i // 2) + ' ' * (50 - i // 2) + ']'
    # \r 为逐字替换，end为输出的结尾，默认是换行，flush为刷新缓存区
    print(f"\r{bar} {i:3}%", end='', flush=True)
    #增加时间间隔，实现动态的效果
    time.sleep(0.05)
print()