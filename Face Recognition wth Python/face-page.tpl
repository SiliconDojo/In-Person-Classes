<h1>Face App</h1>

<form action="/" method="post" enctype="multipart/form-data">
<input type="file" name="upload">
<input type="submit" value="Upload">
</form>
<hr>
% if pic1 != 'NONE':
    {{ pic1 }}<br>
    <img style='height:200px;width:auto;' src='./pic/pic_compare/{{pic1}}'>
    <hr>
    {{ info }}<br>
    <img style='height:200px;width:auto;' src='./pic/{{pic2}}'>
%elif info == 'No face detected':
    {{ pic1 }}<br>
    <img style='height:200px;width:auto;' src='./pic/pic_compare/{{pic1}}'>
    <hr>
    {{ info }}<br>
% else:
    <p>No Image Submitted</p>
