#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;

$ok = 1;
$weight = 285;

$login = $cgi->param('login');
$email = $cgi->param('email');
$name = $cgi->param('name');
$feet = $cgi->param('feet');
$inches = $cgi->param('inches');
$weight = $cgi->param('weight');
$style = $cgi->param('style');
$move = $cgi->param('move');
$mtype = $cgi->param('mtype');
$str = $cgi->param('str');
$spe = $cgi->param('spe');
$vit = $cgi->param('vit');
$cha = $cgi->param('cha');
$points = 20 - $str - $spe - $vit - $cha;

$lock = $cgi->param('fpass');

$leagueid = $ARGV[0];
openleague($leagueid);

$size = keys(%roster);
if($size > $roster{'admin'}[$l_max]){
  error("This league is currently full");
  exit;
}


if($ARGV[1] eq 'create'){
	$pass = chr(int(rand(26)+97)).chr(int(rand(26)+97)).chr(int(rand(26)+97)).chr(int(rand(26)+97)).chr(int(rand(26)+97)).chr(int(rand(26)+97)).chr(int(rand(26)+97)).chr(int(rand(26)+97));

	$hasopponent = 0;
	$wins = 0;
	$losses = 0;

	if($roster{'admin'}[$l_lock] ne '' and $roster{'admin'}[$l_lock] ne $lock){
	  push(@errors,"Fed is locked");
	}


	if($login =~ m/ /){
	  push(@errors,"Your login may not contain spaces");
	  $login = "";
	}

	if($login =~ m/\t/){
	  push(@errors,"Your login may not contain tabs");
	  $login = "";
	}

	if($email =~ m/ /){
	  push(@error,"Invalid Email Address");
	  $email = "";
	}

	if(($email =~ /@/) == 0){
	  push(@error,"Invalid Email Address");
	  $email = "";
	}

	if(exists($roster{$login})){
	  push(@errors,"<b>$login</b> already in use");
	  $login = "";
	}

	@allkeys = keys(%roster);
	foreach $key (@allkeys){
	  if($roster{$key}[$c_email] eq $email){
	    push(@errors,"A wrestlers is already registered to <b>$email</b>");
	    $email = "";
	  }
	}
	
	if(length($login) > 7 or length($login) < 3){
	  push(@errors,"Login must be between 3 and 7 characters");
	}

	if(length($email) < 6){
	  push(@errors,"Invalid email address");
	}

	if(length($name) < 1){
	  push(@errors,"Name required");
	}
	
	if($feet < 5 or $feet > 7 or $inches < 0 or $inches > 11){
	  push(@errors,"Height Invalid");
	}

	if($weight < 150 or $weight > 450){
	  push(@errors,"Invalid weight");
	}

	if(length($move) < 1){
	  push(@errors,"Move Required");
	}

	if($points < 0){
	  push(@errors,"Invalid amount of points used");
	}

	if(@errors == 0){



	$roster{$login}[$c_login] = $login;
	$roster{$login}[$c_name] = $name;
	$roster{$login}[$c_email] = $email;
	$roster{$login}[$c_pass] = encrypt($pass);
	$roster{$login}[$c_feet] = $feet;
	$roster{$login}[$c_inches] = $inches;
	$roster{$login}[$c_weight] = $weight;
	$roster{$login}[$c_style] = $style;
	$roster{$login}[$c_move] = $move;
	$roster{$login}[$c_mtype] = $mtype;
	$roster{$login}[$c_str] = $str;
	$roster{$login}[$c_spe] = $spe;
	$roster{$login}[$c_vit] = $vit;
	$roster{$login}[$c_cha] = $cha;
	$roster{$login}[$c_points] = $points;
	$roster{$login}[$c_hasopp] = 0;
	$roster{$login}[$c_wins] = 0;
	$roster{$login}[$c_losses] = 0;
	$roster{$login}[$c_title] = "";
	$roster{$login}[$c_challenges] = "";
	$roster{$login}[$c_logintime] = time();
	$roster{$login}[$c_postedrp] = 0;
	$roster{$login}[$c_defaultpass] = $pass;
	$roster{$login}[$c_stable] = "";

	saveleague($leagueid);

	error("<b>$name</b> has been created for <b>$login</b>. Your Password is <b>$pass</b>");
	exit(0);
	}
}

my($font) = $roster{'admin'}[$l_fcolor];
my($table) = $roster{'admin'}[$l_tcolor];
my($bgcolor) = $roster{'admin'}[$l_bgcolor];
my($link) = $roster{'admin'}[$l_lcolor];
my($background) = $roster{'admin'}[$l_background];

printheader('Create A Wrestler');
print <<EOF;
<p>
<form method=post action=$script_path/create.cgi?$leagueid+create>
<table cellpadding=7 cellspacing=0 bgcolor=$table border=0>
<tr><td colspan=2 align=center><font face=verdana color=$font size=2>
EOF

$num = @errors;
if($num > 0){
 print "create incounterd $num errors:<br>\n";
 foreach $txt (@errors){
  print "$txt<br>\n";
 }
}

print <<EOF;
Please do not create someone<br> who is already on the <a href=$script_path/roster.cgi?$leagueid>Roster</a></font></td></tr>
EOF

if($roster{'admin'}[$l_lock] ne ''){
  print "<tr><td align=right><font face=verdana color=$font size=2>Fed Pass:</font></td><td><font face=verdana color=$font size=2><input name=\"fpass\" type=password maxlength=7 size=7></font></td></tr>\n";
}

print <<EOF;
<tr><td align=right><font face=verdana color=$font size=2>login</font></td><td><font face=verdana color=$font size=2><input name="login" type=text value="$login" maxlength=7 size=7></font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Email address</font></td><td><font face=verdana color=$font size=2><input name="email" value="$email" type=text maxlength=69 size=20></font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Wrestler Name</font></td><td><font face=verdana color=$font size=2><input name="name" value="$name" type=text maxlength=69 size=20></font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Height</font></td><td><font face=verdana color=$font size=2><input name="feet" value="$feet" type=text maxlength=1 size=1 value="6">ft.<input name="inches" value="$inches" type=text maxlength=2 size=2 value="3">inches (5'0" - 8')</font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Weight</font></td><td><font face=verdana color=$font size=2><input name="weight" value="$weight" type=text maxlength=3 size=3 value=$weight >lbs. (150-450)</font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Style</font></td><td>
<font face=verdana color=$font size=2>
<select name="style">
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
</td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Finisher (Name Only)</font></td><td><font face=verdana color=$font size=2><input name="move" value="$move" type=text maxlength=25 size=25></font></td></tr>
<tr><td align=right>&nbsp;</td><td><font face=verdana color=$font size=2><input type=radio name="mtype" value=0 checked>Knock Out <input type=radio name="mtype" value=1>Submission</font></td></tr>
<tr><td colspan=2 align=center><font face=verdana color=$font size=2>Distribute <b>20</b> Training Points (TP) to these attributes</font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Strength</font></td><td align=left><font face=verdana color=$font size=2><input name="str" value="$str" type=text maxlength=3 size=3> - Damage, Lift ability</font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Speed</font></td><td align=left><font face=verdana color=$font size=2><input name="spe" value="$spe" type=text maxlength=3 size=3> - Dodge ablity</font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Vitality</font></td><td align=left><font face=verdana color=$font size=2><input name="vit" value="$vit" type=text maxlength=3 size=3> - Life</font></td></tr>
<tr><td align=right><font face=verdana color=$font size=2>Charisma</font></td><td align=left><font face=verdana color=$font size=2><input name="cha" value="$cha" type=text maxlength=3 size=3> - Comeback</font></td></tr>
<tr><td colspan=2 align=center><font face=verdana color=$font size=2>Creating a wrestler could take up to two minutes!<br> Please wait for the process to complete.</font></td></tr>
<tr><td>&nbsp;</td><td align=left><font face=verdana color=$font size=2><input type=reset value=reset> <input type=submit value=Create></font></td></tr>

</table>
</form>


</table>
<font face=verdana color=$font size=2>Copyright 1999<br><a href="http://www.geeksoft.net/">Geeksoft</a></font>
</center>
</body>
</html>


EOF

