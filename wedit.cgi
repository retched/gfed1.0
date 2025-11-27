#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;
 
if($ARGV[0] eq ''){
  error("leagueID not specified");
}

if($ARGV[1] eq ''){
  error("userID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);

$pass = $cgi->param('pass');

if($ARGV[1] eq 'update'){
  if(encrypt($pass) ne $roster{'admin'}[$l_pass]){
    error("Invalid Password");
    exit;
  }
  $tlogin = $cgi->param('login');
  update();
}else{
  $tlogin = $ARGV[1];
  if(encrypt($ARGV[2]) ne $roster{'admin'}[$l_pass]){
    error("Invalid Password");
    exit;
  }
  $pass = $ARGV[2];
}

  my($msg) = shift(@_);
  my($font) = $roster{'admin'}[$l_fcolor];
  my($table) = $roster{'admin'}[$l_tcolor];
  my($bgcolor) = $roster{'admin'}[$l_bgcolor];
  my($link) = $roster{'admin'}[$l_lcolor];
  my($background) = $roster{'admin'}[$l_background];
  $days = int((time() - $roster{$tlogin}[$c_logintime])/86400);

  $roster{$tlogin}[$c_name] =~ s/"/'/g;
  $roster{$tlogin}[$c_title] =~ s/"/'/g;
  $roster{$tlogin}[$c_stable] =~ s/"/'/g;

print "Content-type: text/html\n\n";
print <<EOF;
<html>
<title>G-Fed Wrestler Editor</title>
<BODY BACKGROUND="$image_path/$background" BGCOLOR="$bgcolor" LINK="$link" ALINK="$link" VLINK="$link">
<BASEFONT FACE="verdana, arial, helvetica" COLOR="$font" SIZE="2">
<center>
<h2>Wrestler Editor</h2>

   <FORM METHOD=POST ACTION="$script_path/wedit.cgi?$leagueid+update">
   <INPUT TYPE="HIDDEN" NAME="login" VALUE="$tlogin">
   <INPUT TYPE="HIDDEN" NAME="pass" VALUE="$pass">

<table BGCOLOR="$table" CELLPADDING="5">
<tr>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Name</font></td>
  <td colspan=3><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name=name type=text value="$roster{$tlogin}[$c_name]" size=25></font></td>
</tr>

<tr>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Weight</font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name=weight type=text value="$roster{$tlogin}[$c_weight]" size=5></font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Height</font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name=feet type=text value="$roster{$tlogin}[$c_feet]" size=1>'<input name=inches type=text value="$roster{$tlogin}[$c_inches]" size=2>"</font></td>
</tr>

<tr>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Style</font></td><td colspan=3>
  <FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">
  <select name="style">
  <option value="$roster{$tlogin}[$c_style]">$types[$roster{$tlogin}[$c_style]]
  <option value=0>Brawler
  <option value=1>Mat Technition
  <option value=2>Luchadore
  <option value=3>High Flyer
  <option value=4>Big Man
  <option value=5>Martial Artist
  <option value=6>Hardcore
  <option value=7>Woman Valet
  <option value=8>Manager
  <option value=9>Woman Wrestler
  <option value=10>All-Rounder
  </select>
  </font>
  </td>
</tr>

<tr>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Wins</font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name="wins" type=text value="$roster{$tlogin}[$c_wins]" size=5></font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Losses</font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name="losses" type=text value="$roster{$tlogin}[$c_losses]" size=5></font></td>
</tr>

<tr>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Stable</font></td>
  <td colspan=3><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name="stable" type=text value="$roster{$tlogin}[$c_stable]" size=25></font></td>
</tr>

<tr>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Title</font></td>
  <td colspan=3><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name="title" type=text value="$roster{$tlogin}[$c_title]" size=25></font></td>
</tr>

<tr>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Strength</font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name="str" type=text value="$roster{$tlogin}[$c_str]" size=5></font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Speed</font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name="spe" type=text value="$roster{$tlogin}[$c_spe]" size=5></font></td>
</tr>

<tr>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Vitality</font></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name="vit" type=text value="$roster{$tlogin}[$c_vit]" size=5></td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">Charisma</td>
  <td><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input name="cha" type=text value="$roster{$tlogin}[$c_cha]" size=5></td>
</tr>

<tr>
  <td colspan=4 align=center><FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1"><input type=submit value="Save Changes"> <input type=button value="Close" onclick="self.close();"></FONT></td>
</tr>

<tr><td colspan=4>
<FONT COLOR=$roster{'admin'}[$l_fcolor] SIZE="1">
<li>Days since last login: $days
<li>Default Password: $roster{$tlogin}[$c_defaultpass]
<li>email: <A HREF="mailto:$roster{$tlogin}[$c_email]"><b>$roster{$tlogin}[$c_email]</b></A>
</FONT>
</td></tr>

</table>

</body>
</html>

EOF


sub update{
 $roster{$tlogin}[$c_name] = $cgi->param('name');
 $roster{$tlogin}[$c_weight] = $cgi->param('weight');
 $roster{$tlogin}[$c_feet] = $cgi->param('feet');
 $roster{$tlogin}[$c_inches] = $cgi->param('inches');
 $roster{$tlogin}[$c_style] = $cgi->param('style');
 $roster{$tlogin}[$c_wins] = $cgi->param('wins');
 $roster{$tlogin}[$c_losses] = $cgi->param('losses');
 $roster{$tlogin}[$c_stable] = $cgi->param('stable');
 $roster{$tlogin}[$c_title] = $cgi->param('title');
 $roster{$tlogin}[$c_str] = $cgi->param('str');
 $roster{$tlogin}[$c_spe] = $cgi->param('spe');
 $roster{$tlogin}[$c_vit] = $cgi->param('vit');
 $roster{$tlogin}[$c_cha] = $cgi->param('cha');

 saveleague($leagueid);

  }

