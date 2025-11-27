#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

open(INFILE,$file_path."lid.txt");

print "Content-type: text/html\n\n";

print <<EOF;

<table border=0 cellpadding=0 cellspacing=0 width=615>
<tr>
  <td width=5>&nbsp;</td>
  <td align=left valign=top width=115>
  <font STYLE="font-size:11px;" face=arial color=black>
<!--LEFT BAR-->

<b>G-Fed 1.0</b><br>
<a class="glink" href=$script_path/index.shtml>Main</a><br>
<a class="glink" href=$script_path/viewleagues.cgi>View Leagues</a><br>
<a class="glink" href=$script_path/createleagues.cgi>Create League</a><br>

<!--END LEFT BAR-->
  </font>
  </td>
  <td width=10></td>
  <td valign=top align=left width=350>
  <font STYLE="font-size:12px;" face=arial>
<!--CONTENT-->

<center><h3>Current League List</h3></center>

EOF

$count = 0;
$users = 0;
$lnum = 1;
while(<INFILE>){
  $line = $_;
  chomp($line);
  openleague($line);
  $size = keys(%roster)-1;
  $name = $roster{'admin'}[$l_name];
  $name = substr($name,0,45);
  $name =~ s/>/&gt;/g;
  $name =~ s/</&lt;/g;
  
  print "<DT>$lnum) <a href=$script_path/login.cgi?$line>$name</a> ($size/$roster{'admin'}[$l_max])";
  if($roster{'admin'}[$l_lock] ne ''){
    print " <font color=red><b><i>Locked</i></b></font>";
  }
  print "\n";
  $count += $roster{'admin'}[$l_hits];
  $users += $size;
  $lnum++;
  undef(%roster);
}


print <<EOF;
<p>
  <DT><b>$users</b> total users in G-Fed
  <DT><b>$count</b> total hits
<!--END CONTENT-->
  </font>
  </td>
</tr> 
</table>

EOF

