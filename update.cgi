#!/usr/bin/perl
push(@INC,"D:/inetpub/hosted/geeksoft.com/fed/");
require('gfed.pl');

use CGI;
$cgi = new CGI;
 
if($ARGV[0] eq ''){
  error("leagueID not specified");
}

$leagueid = $ARGV[0];
openleague($leagueid);

$login = $cgi->param('login');
$pass = $cgi->param('pass');

if($login eq 'admin' and encrypt($pass) eq $roster{'admin'}[$l_pass]){
  @todel = $cgi->param('todel');
  foreach $tlogin (@todel){
    if($roster{$tlogin}[$c_hasopp]){
      ($opplogin,$type,$title) = split(/\+/,$roster{$tlogin}[$c_challenges]);
      if(exists($roster{$opplogin})){
        $roster{$opplogin}[$c_challenges] = "";
        $roster{$opplogin}[$c_hasopp] = 0;
      }
    }
    delete($roster{$tlogin});
  }

  $max = $cgi->param('s_max');
  if($max < 1){$max = 1;}
  if($max > 50){$max = 50;}
  $roster{'admin'}[$l_max] = $max;
  $roster{'admin'}[$l_event] = $cgi->param('event');
  $roster{'admin'}[$l_lock] = $cgi->param('lock');
  if($cgi->param('eventlock') eq 'lock'){
    $roster{'admin'}[$l_eventlock] = 1;
  }else{
    $roster{'admin'}[$l_eventlock] = 0;
  }

  $pass2 = $cgi->param('newpass');

  if(encrypt($cgi->param('oldpass')) eq $roster{'admin'}[$l_pass] and
     $cgi->param('newpass') eq $cgi->param('newpass2') and
     length($pass2) > 7)
  {
    $roster{'admin'}[$l_pass] = encrypt($pass2);
  }

  $roster{'admin'}[$l_name] = $cgi->param('lname');
  $roster{'admin'}[$l_oname] = $cgi->param('oname');

  saveleague($leagueid);
  printadmin();
  exit;
}else{
  error("You do not have access to this script");
}
