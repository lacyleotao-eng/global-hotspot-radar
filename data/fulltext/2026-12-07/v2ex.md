# 做了个给独立博客用的评论系统 - V2EX

给独立博客加评论区大概有这几条路：

Disqus 国内慢、还经常打不开；

Giscus 要求读者有 GitHub；

Valine / Twikoo / Waline 要自己维护后端或云服务。

前面两种我都试过，总感觉差点意思。于是做了一个更简单的版本：博客端只需要加一行代码，就拥有了评论区。

博主不需要维护后端，读者登录方式也支持 GitHub 或邮箱。评论数据和

indi.blog

打通，多一个曝光入口。

支持 Hexo / Hugo / Astro / Next.js / WordPress...，有

接入说明和给 AI agent 的提示词

。

例子

https://t9t.io/blog/zh/8

使用方法：

在文章模板里加两行即可

<div id="indi-comments"></div>
<script src="https://indi.blog/embed.js" defer></script>

详见：

https://indi.blog/embed/help

欢迎大家试用和反馈
